You are given a connected undirected weighted graph with `n` nodes and `m` edges. For each edge, compute the cost of a minimum spanning tree that is forced to include that edge.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains three integers `a b w`: an edge between nodes `a` and `b` with weight `w`. The graph is connected and simple.

**Output**

For each edge in input order, print the minimum spanning tree cost when that edge must be included, each on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ w ≤ 10^9
