You are given a directed graph with `n` nodes and `m` weighted edges. Find the minimum total weight of a path from node `1` to node `n` that uses exactly `k` edges. A path may visit nodes and edges several times.

**Input**

- The first line contains `n`, `m` and `k`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: an edge from `a` to `b` with weight `c`.

**Output**

Print the minimum weight, or `-1` if no path with exactly `k` edges exists.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ m ≤ n(n−1)
- 1 ≤ k ≤ 10^9
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
