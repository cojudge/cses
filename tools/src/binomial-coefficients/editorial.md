## Approach

Precompute factorials modulo the prime `1_000_000_007` up to the largest `a` occurring in any query, and also inverse factorials (the top one via Fermat's little theorem, the rest by walking downwards). Each binomial coefficient is then `fact[a] * invFact[b] * invFact[a-b] mod MOD`, an O(1) lookup per query instead of recomputing factorials.

## Complexity Analysis

- **Time Complexity:** O(maxA + n) for precomputation and all queries
- **Space Complexity:** O(maxA)
