You are given a tree with `n` nodes. Count the paths in the tree that consist of at least `k1` and at most `k2` edges. A path is determined by its two (distinct) endpoints, so a path and its reverse are the same path.

**Input**

- The first line contains `n`, `k1` and `k2`.
- Each of the next `n - 1` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`. The nodes are numbered `1, 2, ..., n`.

**Output**

The number of paths whose number of edges lies between `k1` and `k2` inclusive.

**Constraints:**

- 1 ≤ k1 ≤ k2 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
