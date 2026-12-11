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

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    if (!(cin >> s)) return 0;
    int n = (int)s.size();

    int counts[26] = {0};
    for (char ch : s) {
        if ('a' <= ch && ch <= 'z') counts[ch - 'a']++;
        else if ('A' <= ch && ch <= 'Z') counts[ch - 'A']++;
    }

    vector<long long> fact(n + 1), inv_fact(n + 1);
    fact[0] = 1;
    for (int i = 1; i <= n; ++i) fact[i] = fact[i - 1] * i % MOD;
    inv_fact[n] = mod_pow(fact[n], MOD - 2);
    for (int i = n; i > 0; --i) inv_fact[i - 1] = inv_fact[i] * i % MOD;
    auto choose = [&](int nn, int kk) -> long long {
        if (kk < 0 || kk > nn) return 0;
        return fact[nn] * inv_fact[kk] % MOD * inv_fact[nn - kk] % MOD;
    };

    // Inclusion-exclusion over merges of equal letters. For a letter
    // occurring c times, gluing it into c-j blocks (j merges) can be
    // done in C(c-1, j) ways, and the blocks of all letters (n-J blocks
    // for J total merges) permute in (n-J)! / prod(c-j)! ways. The DP
    // accumulates prod C(c-1, j) / (c-j)! over letters by total merges.
    vector<long long> dp(n + 1, 0), next(n + 1, 0);
    dp[0] = 1;
    int cur_max = 0;
    for (int c : counts) {
        if (c == 0) continue;
        fill(next.begin(), next.end(), 0);
        for (int used = 0; used <= cur_max; ++used) {
            if (dp[used] == 0) continue;
            for (int j = 0; j < c; ++j) {
                long long factor = choose(c - 1, j) * inv_fact[c - j] % MOD;
                next[used + j] = (next[used + j] + dp[used] * factor) % MOD;
            }
        }
        dp.swap(next);
        cur_max += c - 1;
    }

    long long answer = 0;
    for (int j = 0; j <= cur_max; ++j) {
        long long term = dp[j] * fact[n - j] % MOD;
        answer += (j % 2 == 0) ? term : -term;
        answer %= MOD;
    }
    if (answer < 0) answer += MOD;
    cout << answer << '\n';
    return 0;
}
