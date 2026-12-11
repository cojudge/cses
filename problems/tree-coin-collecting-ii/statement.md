You are given a tree with `n` nodes, and some nodes contain a coin (at least one does). Answer `q` queries: what is the length (number of edges) of a shortest walk that starts at node `a`, ends at node `b`, and visits every node that has a coin? Nodes and edges may be visited several times.

**Input**

- The first line contains `n` and `q`. The nodes are numbered `1, 2, ..., n`.
- The second line contains `n` integers `c[1], ..., c[n]`: `c[i] = 1` if node `i` has a coin, otherwise `0`.
- Each of the next `n − 1` lines contains two integers `a` and `b`: an edge of the tree.
- Each of the next `q` lines contains two integers `a` and `b`: a query.

**Output**

For each query, print the length of the shortest walk.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
- at least one node has a coin
