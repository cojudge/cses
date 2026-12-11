You are given a connected simple undirected graph with `n` nodes and `m` edges. A walk moves along one edge per turn; nodes and edges may be repeated.

Answer `q` queries: is there a walk that starts at node `a` and is at node `b` after exactly `x` turns?

**Input**

- The first line contains `n`, `m` and `q`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge between `a` and `b`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `q` lines contains a query `a b x`.

**Output**

For each query print `YES` or `NO` on its own line.

**Constraints:**

- 2 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ q ≤ 10^5
- 0 ≤ x ≤ 10^9
