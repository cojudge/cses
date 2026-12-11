## Approach

Scan the given prefix keeping the balance of opening minus closing brackets; if it ever goes negative there is no completion. Otherwise the suffix is a walk from the final balance `b` back to `0` in `r` steps that never drops below zero, which is impossible unless `r ≥ b` and `r` and `b` have the same parity. With `u = (r-b)/2` opening brackets in the suffix there are `C(r, u)` unrestricted walks, and the reflection principle says the bad ones (those hitting `-1`) are counted by `C(r, u-1)`, so the answer is the difference of the two binomials modulo `1\,000\,000\,007`, evaluated with precomputed factorials and inverse factorials.

## Complexity Analysis

- **Time Complexity:** O(n) for the prefix scan and the factorial tables in the worst case
- **Space Complexity:** O(n)
