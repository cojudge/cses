## Approach

For `N = prod p_i^e_i` the divisor count is `D = prod (e_i + 1)`, and the divisor sum factors as `prod (1 + p_i + ... + p_i^e_i)`, each geometric sum evaluated modulo `1_000_000_007` as `(p_i^(e_i+1) - 1) / (p_i - 1)` using a Fermat inverse of `p_i - 1`. In the product of all divisors, `p_i` appears with exponent `e_i * D / 2`. Every `p_i` is coprime to the modulus, so that exponent may be reduced modulo `10^9 + 6`; the halving must be done on an actually even factor, using `D` modulo `2 * (10^9 + 6)` when `D` is even, or halving each `e_i` (all even) when `D` is odd.

## Complexity Analysis

- **Time Complexity:** O(n log MOD) for n modular exponentiations
- **Space Complexity:** O(n) to store the factorization
