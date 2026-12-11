You are given a tree with `n` nodes, numbered `1, 2, ..., n`. The distance between two nodes is the number of edges on the path connecting them.

For each node, add up its distances to all other nodes and report that sum. A node contributes `0` to the sum for itself.

**Input**

- The first line contains `n`.
- Then there are `n - 1` lines, each with two integers `a` and `b` meaning there is an edge between nodes `a` and `b`.

**Output**

`n` integers, separated by spaces: for each node `1, 2, ..., n` in order, the sum of its distances to all other nodes.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
