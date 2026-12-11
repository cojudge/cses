You are given a tree with `n` nodes, some of which contain a coin (at least one coin exists). For a query `(a, b)`, consider all paths that start at `a`, end at `b`, and visit at least one coin node (the path may revisit nodes and may be longer than the direct `a`-`b` route). Find the minimum possible length (number of edges) of such a path.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `c1, ..., cn`: `ci = 1` if node `i` has a coin, else `0`.
- Then there are `n - 1` lines describing the edges of the tree.
- Finally, there are `q` lines, each with two integers `a` and `b`.

**Output**

For each query, print the minimum length of an `a`-to-`b` path that visits a coin node.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
