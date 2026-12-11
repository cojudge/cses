You are given a tree with `n` nodes, numbered `1, 2, ..., n`. The distance between two nodes is the number of edges on the path connecting them.

For each node, find the greatest of its distances to all other nodes — that is, the length of the longest path that starts at that node.

**Input**

- The first line contains `n`.
- Then there are `n - 1` lines, each with two integers `a` and `b` meaning there is an edge between nodes `a` and `b`.

**Output**

`n` integers, separated by spaces: for each node `1, 2, ..., n` in order, its maximum distance to another node.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
