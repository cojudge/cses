## Approach

Every entry must divide `k`, since `lcm(a[i], a[i+1]) = k`. Factor `k` into prime powers: for a prime power `p^e` only the exponents of the entries matter, each in `0..e`, and every adjacent pair must attain `e` at least once — no two consecutive exponents below `e`. Counting such sequences by whether they end with `e` or below it gives a `2×2` matrix recurrence (`A' = A + B`, `B' = e·A`) raised to the power `n−1`. The prime powers are independent, so the answer is the product of the per-prime counts modulo `1,000,000,007`.

## Complexity Analysis

- **Time Complexity:** O(t · (√k trial division + distinct primes · log n)) per test case
- **Space Complexity:** O(1) besides the cache of exponent counts
