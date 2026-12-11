## Approach

For a single query the classic greedy is optimal: from the current time, watch the movie that ends earliest among those starting no earlier than now, and repeat. Precompute `finishAt[t]`, the earliest end time of a movie starting at time `≥ t`, with a suffix minimum over all time points. One greedy step moves from time `t` to `finishAt[t]`. After the first movie we are always at some end time, so build binary lifting tables over the distinct end times: `jump[j][v]` is where `2^j` further steps lead. A query takes the first step from `a`, then takes the largest jumps that stay `≤ b`, counting the movies.

## Complexity Analysis

- **Time Complexity:** O(T + (n + q) log n), with T = 10^6 time points
- **Space Complexity:** O(T + n log n)
