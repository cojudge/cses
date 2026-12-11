You are given a tree with `n` nodes. Count the paths in the tree that consist of exactly `k` edges. A path is determined by its two (distinct) endpoints, so a path and its reverse are the same path.

**Input**

- The first line contains `n` and `k`.
- Each of the next `n - 1` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`. The nodes are numbered `1, 2, ..., n`.

**Output**

The number of paths with exactly `k` edges.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
