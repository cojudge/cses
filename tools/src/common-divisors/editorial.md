## Approach

A value `d` can occur as the greatest common divisor of a pair exactly when at least two array elements are multiples of `d`. Build a frequency table of the values, then scan `d` from the maximum value downwards, counting array elements divisible by `d` with a sieve-style loop over multiples. The first `d` whose count reaches two is the largest achievable gcd. The scan usually stops early, and even the full sieve over 10^6 is cheap.

## Complexity Analysis

- **Time Complexity:** O(M log M) worst case for maximum value M (most scans stop early), plus O(n) to build frequencies
- **Space Complexity:** O(M)
