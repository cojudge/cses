You are given two *unrooted* trees on the same set of nodes `1, ..., n`. The trees are *isomorphic* if one can be drawn to look exactly like the other: there is a bijection between their nodes that maps edges to edges (there is no distinguished root that must be preserved).

For each test case, determine whether the two unrooted trees are isomorphic.

**Input**

- The first line contains `t`, the number of tests.
- For each test: a line with `n`, then `n - 1` lines describing the edges of the first tree, then `n - 1` lines describing the edges of the second tree.

**Output**

For each test, print `YES` if the trees are isomorphic, otherwise print `NO`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n ≤ 10^5
- The sum of all `n` over tests is at most 10^5
