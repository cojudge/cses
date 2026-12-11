## Approach

Viewing each number as a 30-bit vector over GF(2), the subset xors are exactly the linear span of the input. Build a xor basis by Gaussian elimination: each number is reduced by the basis vectors with matching leading bits, and if something non-zero remains it becomes a new vector. With `r` basis vectors, every combination of them gives a different value, so the answer is `2^r` (at most `2^30`, which fits comfortably in 64 bits).

## Complexity Analysis

- **Time Complexity:** O(n · log C), with C = 10^9
- **Space Complexity:** O(log C)
