#include <bits/stdc++.h>
using namespace std;

constexpr long long MOD = 1'000'000'007LL;

long long mod_pow(long long base, long long exp) {
    long long result = 1;
    base %= MOD;
    while (exp > 0) {
        if (exp & 1) result = result * base % MOD;
        base = base * base % MOD;
        exp >>= 1;
    }
    return result;
}

struct Query {
    int n, a, b;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    vector<Query> queries(t);
    int max_n = 0, max_m = 0;
    for (int i = 0; i < t; ++i) {
        cin >> queries[i].n >> queries[i].a >> queries[i].b;
        max_n = max(max_n, queries[i].n);
        if (queries[i].a + queries[i].b <= queries[i].n)
            max_m = max(max_m, queries[i].a + queries[i].b);
    }

    vector<long long> fact(max_n + 1), inv_fact(max_n + 1);
    fact[0] = 1;
    for (int i = 1; i <= max_n; ++i) fact[i] = fact[i - 1] * i % MOD;
    inv_fact[max_n] = mod_pow(fact[max_n], MOD - 2);
    for (int i = max_n; i > 0; --i) inv_fact[i - 1] = inv_fact[i] * i % MOD;
    auto choose = [&](int nn, int kk) -> long long {
        if (kk < 0 || kk > nn) return 0;
        return fact[nn] * inv_fact[kk] % MOD * inv_fact[nn - kk] % MOD;
    };

    // A game is a turn ordering times a matching between the players'
    // cards: a permutation sigma of 1..n (second player's card matched
    // to first player's card i) together with an ordering of the n
    // turns. If sigma has a excedances (sigma[i] < i), b deficiencies
    // (sigma[i] > i) and c = n-a-b fixed points, the game has scores
    // a and b. The number of such sigma is C(n, c) times the number
    // D(a+b, a) of derangements with a excedances, computed by
    // inclusion-exclusion over forced fixed points from Eulerian
    // numbers E(k, a), accumulated row by row below.
    vector<long long> deranged(t, 0);
    vector<char> valid(t);
    for (int i = 0; i < t; ++i) valid[i] = queries[i].a + queries[i].b <= queries[i].n;

    vector<long long> row(max_m + 1, 0), nxt(max_m + 1, 0);
    row[0] = 1;  // E(0, 0)
    for (int k = 0; k <= max_m; ++k) {
        for (int i = 0; i < t; ++i) {
            if (!valid[i]) continue;
            int m = queries[i].a + queries[i].b;
            int a = queries[i].a;
            if (k > m || a > k || row[a] == 0) continue;
            long long term = choose(m, k) * row[a] % MOD;
            deranged[i] += ((m - k) % 2 == 0) ? term : -term;
            if (deranged[i] >= (1LL << 62) || deranged[i] <= -(1LL << 62))
                deranged[i] %= MOD;
        }
        if (k == max_m) break;
        // Build E(k+1, *) from E(k, *):
        // E(n, a) = (n-a) E(n-1, a-1) + (a+1) E(n-1, a), with n = k+1.
        int n = k + 1;
        fill(nxt.begin(), nxt.end(), 0);
        for (int a = 0; a < n; ++a) {
            long long value = (a + 1LL) * row[a];
            if (a > 0) value += (n - a) * row[a - 1];
            nxt[a] = value % MOD;
        }
        row.swap(nxt);
    }

    for (int i = 0; i < t; ++i) {
        if (!valid[i]) {
            cout << 0 << '\n';
            continue;
        }
        int n = queries[i].n;
        int c = n - queries[i].a - queries[i].b;
        long long d = deranged[i] % MOD;
        if (d < 0) d += MOD;
        long long answer = fact[n] * choose(n, c) % MOD * d % MOD;
        cout << answer << '\n';
    }
    return 0;
}
