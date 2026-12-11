## Approach

Every entry must divide `k`, since `lcm(a[i], a[i+1]) = k`. Factor `k` into prime powers: for a prime power `p^e` only the exponents of the entries matter, each in `0..e`, and every adjacent pair must attain `e` at least once — no two consecutive exponents below `e`. Counting such sequences by whether they end with `e` or below it gives a `2×2` matrix recurrence (`A' = A + B`, `B' = e·A`) raised to the power `n−1`. The prime powers are independent, so the answer is the product of the per-prime counts modulo `1,000,000,007`.

## Complexity Analysis

- **Time Complexity:** O(t · (√k trial division + distinct primes · log n)) per test case
- **Space Complexity:** O(1) besides the cache of exponent counts

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

using Matrix = array<array<long long, 2>, 2>;

Matrix multiply(const Matrix& a, const Matrix& b) {
    Matrix c{};
    for (int i = 0; i < 2; ++i) {
        for (int j = 0; j < 2; ++j) {
            long long value = 0;
            for (int t = 0; t < 2; ++t) {
                value = (value + a[i][t] * b[t][j]) % MOD;
            }
            c[i][j] = value;
        }
    }
    return c;
}

// Sequences of length n over the exponents 0..e in which every two
// neighbours attain the maximum e at least once (no two consecutive
// exponents below e). With A = sequences ending in e and
// B = sequences ending below e, one step is A' = A + B, B' = e * A,
// starting from (A, B) = (1, e) at length 1.
long long count_for_exponent(long long e, long long n, map<pair<long long, long long>, long long>& cache) {
    if (n == 1) return (e + 1) % MOD;
    auto key = make_pair(e, n);
    auto found = cache.find(key);
    if (found != cache.end()) return found->second;

    Matrix base = {{{1, 1}, {e % MOD, 0}}};
    Matrix result = {{{1, 0}, {0, 1}}};
    long long power = n - 1;
    while (power > 0) {
        if (power & 1LL) result = multiply(base, result);
        base = multiply(base, base);
        power >>= 1;
    }
    long long ending_max = (result[0][0] + result[0][1] * (e % MOD)) % MOD;
    long long ending_low = (result[1][0] + result[1][1] * (e % MOD)) % MOD;
    long long total = (ending_max + ending_low) % MOD;
    cache[key] = total;
    return total;
}

vector<int> exponents_of(int k) {
    vector<int> exps;
    int rem = k;
    for (int p = 2; 1LL * p * p <= rem; p += (p == 2 ? 1 : 2)) {
        if (rem % p == 0) {
            int cnt = 0;
            while (rem % p == 0) {
                rem /= p;
                ++cnt;
            }
            exps.push_back(cnt);
        }
    }
    if (rem > 1) exps.push_back(1);
    return exps;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    map<pair<long long, long long>, long long> cache;
    for (int tc = 0; tc < t; ++tc) {
        long long n;
        int k;
        cin >> n >> k;
        // Each a[i] must divide k, and the choices for different
        // primes are independent, so the answer is the product of
        // the per-prime-power counts.
        long long answer = 1;
        for (int e : exponents_of(k)) {
            answer = answer * count_for_exponent(e, n, cache) % MOD;
        }
        cout << answer << '\n';
    }
    return 0;
}
```
