## Approach

The exponent `b^c` is far too large to build, but only its residue matters. If `a` is a multiple of the prime modulus `1_000_000_007`, the answer is `1` when the exponent is zero (`b = 0` and `c > 0`, since `0^0 = 1`) and `0` otherwise. Otherwise `a` is coprime to the modulus, so by Fermat's little theorem `a^k` modulo the prime depends only on `k` modulo `10^9+6`; compute `pow(b, c, MOD-1)` first and then raise `a` to that reduced exponent.

## Complexity Analysis

- **Time Complexity:** O(n log MOD) for n queries, a constant number of binary exponentiations each
- **Space Complexity:** O(1) besides input and output buffers
