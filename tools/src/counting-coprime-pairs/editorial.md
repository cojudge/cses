## Approach

Let `cnt[d]` be the number of array values divisible by `d`, computed sieve-style by summing the value frequencies over multiples of `d`, and let `mu` be the Möbius function. By Möbius inversion the number of pairs whose gcd is exactly `1` equals `sum_d mu[d] * C(cnt[d], 2)`: the term for `mu[d] = ±1` counts pairs sharing the divisor `d` with the inclusion-exclusion sign, and terms with `mu[d] = 0` (some squared prime divides `d`) vanish. The answer fits in 64 bits (at most `C(10^5, 2)`), so all pair counts use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(M log M) for the frequency sieve up to the maximum value M ≤ 10^6, plus O(M log log M) for mu
- **Space Complexity:** O(M)
