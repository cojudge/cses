You are given an undirected simple graph with `n` nodes and `m` edges. Choose a direction for every edge so that in the resulting directed graph every node has an even outdegree (the number of edges leaving the node is even; zero counts as even).

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: an undirected edge between nodes `a` and `b`. The graph is simple (at most one edge between any pair of nodes).

**Output**

Print `m` lines describing the directions of the edges. Each line has two integers `a b` meaning the edge is directed from `a` to `b`. Every given edge must appear exactly once, in one direction or the other. Any valid orientation may be printed.

If no such orientation exists, print only `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
