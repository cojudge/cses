## Approach

Let `g[m]` be the number of array elements that contain all bits of `m` (supersets of `m`), computed with a sum over supersets on masks below the smallest power of two greater than `n`. A non-empty subset has an and that is a superset of `m` exactly when all of its elements are supersets of `m`, so there are `F[m] = 2^g[m] − 1` such subsets. `F` is the superset sum of the wanted exact counts `f`, so run the inverse transform: for each bit, subtract `F[m | bit]` from `F[m]` for every `m` without that bit. Then print `f[0..n]`. Keep every value reduced modulo `10^9 + 7`, and add the modulus after subtractions so values stay non-negative.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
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
```
