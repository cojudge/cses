You are given a rooted tree with `n` nodes, numbered `1, 2, ..., n`, where node `1` is the root. Every node `s` has a value. The subtree of `s` consists of `s` together with all nodes below it in the tree.

Process `q` operations:

- `1 s x`: set the value of node `s` to `x`.
- `2 s`: print the sum of the values in the subtree of `s`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `v[1], ..., v[n]`: the initial value of each node.
- Then there are `n - 1` lines describing the edges, each with two integers `a` and `b`.
- Finally, there are `q` lines describing the operations, each either `1 s x` or `2 s`.

**Output**

For each operation of the second kind, print the requested subtree sum on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b, s ≤ n
- 1 ≤ v[i], x ≤ 10^9
