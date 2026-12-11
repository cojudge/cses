You are given a rooted tree with `n` nodes, numbered `1, 2, ..., n`, where node `1` is the root. Every node has a color. The subtree of a node consists of the node together with all nodes below it in the tree.

For each node, determine how many distinct colors appear in its subtree. A color that occurs several times in the subtree is counted only once.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `c[1], ..., c[n]`: the color of each node.
- Then there are `n - 1` lines describing the edges, each with two integers `a` and `b`.

**Output**

Print `n` integers, separated by spaces: for each node `1, 2, ..., n` in order, the number of distinct colors in its subtree.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c[i] ≤ 10^9
