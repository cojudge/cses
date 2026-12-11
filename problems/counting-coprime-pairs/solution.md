## Approach

Let `cnt[d]` be the number of array values divisible by `d`, computed sieve-style by summing the value frequencies over multiples of `d`, and let `mu` be the Möbius function. By Möbius inversion the number of pairs whose gcd is exactly `1` equals `sum_d mu[d] * C(cnt[d], 2)`: the term for `mu[d] = ±1` counts pairs sharing the divisor `d` with the inclusion-exclusion sign, and terms with `mu[d] = 0` (some squared prime divides `d`) vanish. The answer fits in 64 bits (at most `C(10^5, 2)`), so all pair counts use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(M log M) for the frequency sieve up to the maximum value M ≤ 10^6, plus O(M log log M) for mu
- **Space Complexity:** O(M)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> freq(1000001, 0);
    int maxX = 0;
    for (int i = 0; i < n; ++i) {
        int x;
        cin >> x;
        ++freq[x];
        maxX = max(maxX, x);
    }

    // Möbius function mu[1..maxX] by sieving: mu starts at 1, flips sign
    // for every prime dividing the number, and is 0 as soon as some
    // prime square divides it.
    vector<int> mu(maxX + 1, 1);
    vector<int> primes;
    vector<bool> composite(maxX + 1, false);
    for (int i = 2; i <= maxX; ++i) {
        if (!composite[i]) {
            primes.push_back(i);
            if (1LL * i * i <= maxX) {
                for (int j = i * i; j <= maxX; j += i) composite[j] = true;
            }
        }
    }
    for (int p : primes) {
        for (int m = p; m <= maxX; m += p) mu[m] = -mu[m];
        long long p2 = 1LL * p * p;
        if (p2 <= maxX) {
            for (long long m = p2; m <= maxX; m += p2) mu[(int)m] = 0;
        }
    }
    mu[1] = 1;

    // Answer: sum_d mu[d] * C(cnt[d], 2), where cnt[d] counts array
    // values divisible by d, obtained by summing frequencies over
    // multiples of d. Terms with mu[d] = 0 are skipped.
    long long answer = 0;
    for (int d = 1; d <= maxX; ++d) {
        if (mu[d] == 0) continue;
        long long cnt = 0;
        for (int m = d; m <= maxX; m += d) cnt += freq[m];
        answer += mu[d] * (cnt * (cnt - 1) / 2);
    }
    cout << answer << '\n';
    return 0;
}
```
