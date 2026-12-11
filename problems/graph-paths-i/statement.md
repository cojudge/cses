You are given a directed graph with `n` nodes and `m` edges. Count the paths from node `1` to node `n` that use exactly `k` edges. A path may visit nodes and edges several times.

**Input**

- The first line contains `n`, `m` and `k`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge from `a` to `b`.

**Output**

Print the number of paths modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ m ≤ n(n−1)
- 1 ≤ k ≤ 10^9
- 1 ≤ a, b ≤ n
