#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1'000'000'007LL;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    int bits = 1;
    while ((1 << bits) <= n) bits++;
    int size = 1 << bits;

    // supersetCount[m] = number of elements a with (a & m) == m
    vector<int> supersetCount(size, 0);
    for (int i = 0; i < n; i++) {
        int a;
        cin >> a;
        supersetCount[a]++;
    }
    for (int b = 0; b < bits; b++)
        for (int mask = 0; mask < size; mask++)
            if (!(mask & (1 << b))) supersetCount[mask] += supersetCount[mask | (1 << b)];

    vector<long long> powerOfTwo(n + 1, 1);
    for (int i = 1; i <= n; i++) powerOfTwo[i] = powerOfTwo[i - 1] * 2 % MOD;

    // ways[m] starts as the number of non-empty subsets whose and contains m ...
    vector<long long> ways(size);
    for (int mask = 0; mask < size; mask++)
        ways[mask] = (powerOfTwo[supersetCount[mask]] - 1 + MOD) % MOD;
    // ... and after the inverse superset transform it is the number whose and equals m.
    for (int b = 0; b < bits; b++)
        for (int mask = 0; mask < size; mask++)
            if (!(mask & (1 << b)))
                ways[mask] = (ways[mask] - ways[mask | (1 << b)] + MOD) % MOD;

    string out;
    for (int k = 0; k <= n; k++) {
        if (k) out += ' ';
        out += to_string(ways[k]);
    }
    out += '\n';
    cout << out;
}
