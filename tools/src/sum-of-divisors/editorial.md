## Approach

Swap the order of counting: instead of summing the divisors of each `i`, count how often each candidate divisor `d` appears among all numbers up to `n`. Divisor `d` divides exactly `floor(n/d)` of those numbers, so the answer is the sum over `d` of `d * floor(n/d)`. The quotient `floor(n/d)` is constant on long intervals `[l, r]` (with `r = floor(n / floor(n/l))`), so sum each whole interval at once using the arithmetic-series formula, all modulo 1_000_000_007. There are only O(sqrt(n)) such intervals.

## Complexity Analysis

- **Time Complexity:** O(sqrt(n)) grouped intervals
- **Space Complexity:** O(1)
