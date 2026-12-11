## Approach

If all characters were different there would be `n!` rearrangements. Rearrangements that only swap identical letters are the same string, so divide `n!` by `cnt[c]!` for every letter `c` occurring `cnt[c]` times. Compute factorials and inverse factorials modulo `1_000_000_007` up to `n` once, then multiply `fact[n]` by the inverse factorial of each letter count.

## Complexity Analysis

- **Time Complexity:** O(n + alphabet) for counting, factorials, and the final product
- **Space Complexity:** O(n)
