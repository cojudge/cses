## Approach

Count frequencies of the values (all at most `n`) and, for each `d`, the number `total[d]` of elements divisible by `d` by summing frequencies over multiples. Any non-empty subset of those elements has gcd divisible by `d`, and there are `2^total[d] - 1` of them. Processing `d` from large to small and subtracting the already computed exact counts of its proper multiples (Möbius inversion) leaves the number of subsets whose gcd is exactly `d`, all modulo `1,000,000,007`.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the harmonic multiple sums, dominated by Σ n/d
- **Space Complexity:** O(n)
