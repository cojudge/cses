You are given two rooted trees on the same set of nodes `1, ..., n`, both rooted at node `1`. The trees are *isomorphic* if one can be drawn to look exactly like the other: there is a bijection between their nodes that fixes the root and maps parent-child relationships (children are unordered, so subtrees may be permuted among siblings).

For each test case, determine whether the two rooted trees are isomorphic.

**Input**

- The first line contains `t`, the number of tests.
- For each test: a line with `n`, then `n - 1` lines describing the edges of the first tree, then `n - 1` lines describing the edges of the second tree. Both trees are rooted at node `1`.

**Output**

For each test, print `YES` if the rooted trees are isomorphic, otherwise print `NO`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n ≤ 10^5
- The sum of all `n` over tests is at most 10^5
