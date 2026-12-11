You are given a simple undirected graph with `n` nodes and `m` edges. Colour every node using as few colours as possible so that the two endpoints of every edge get different colours.

**Input**

- The first line contains `n` and `m`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`.

**Output**

First print `k`, the minimum number of colours. Then print `n` integers `c[1], ..., c[n]` with `1 ≤ c[i] ≤ k`: the colour of each node. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 16
- 0 ≤ m ≤ n(n−1)/2
