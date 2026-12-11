## Approach

Simulating `k` teleports is too slow for `k` up to 10^9, so use binary lifting: `jump[j][v]` is the planet reached from `v` after `2^j` teleports, with `jump[0][v] = t[v]` and `jump[j][v] = jump[j−1][jump[j−1][v]]`. Thirty levels cover every `k ≤ 10^9`. A query writes `k` in binary and applies `jump[j]` for each set bit `j`; the order of the jumps does not matter because they are all powers of the same function.

## Complexity Analysis

- **Time Complexity:** O((n + q) log k)
- **Space Complexity:** O(n log k)
