A directed graph has `n` nodes and `m` edges. Answer `q` queries: can node `b` be reached from node `a` by following edges? (Every node can reach itself.)

**Input**

- The first line contains `n`, `m` and `q`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: an edge from `a` to `b`.
- Each of the next `q` lines contains two integers `a` and `b`: a query.

**Output**

For each query, print `YES` if `b` is reachable from `a`, otherwise `NO`.

**Constraints:**

- 1 ≤ n ≤ 5·10^4
- 1 ≤ m, q ≤ 10^5
- 1 ≤ a, b ≤ n
