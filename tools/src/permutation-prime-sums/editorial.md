## Approach

A solution always exists. Let `a` be the identity, so we need a permutation `b` with `i + b[i]` prime for every `i`. Let `top = n` and let `p` be the smallest prime greater than `top`. By Bertrand's postulate `p ≤ 2·top`, so the range `p − top .. top` is non-empty, and setting `b[i] = p − i` maps it onto itself with every sum equal to `p`. The numbers `1 .. p − top − 1` are still unused; they form a smaller instance, so repeat with `top = p − top − 1` until nothing is left. For `n = 1` this gives `1 + 1 = 2`. A sieve up to `2n` provides the primes.

## Complexity Analysis

- **Time Complexity:** O(n log log n) for the sieve, O(n) for the construction
- **Space Complexity:** O(n)
