## Approach

Precompute prefix xors so that `pref[i]` is the xor of the first `i` elements. Xor is its own inverse (`v ^ v = 0`), so xoring the prefix up to `b` with the prefix up to `a-1` cancels everything before `a` and leaves exactly `x[a] ^ ... ^ x[b]`. Each query is then O(1).

## Complexity Analysis

- **Time Complexity:** O(n + q)
- **Space Complexity:** O(n)
