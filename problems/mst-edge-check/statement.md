You are given a connected undirected weighted graph with `n` nodes and `m` edges. For each edge, determine whether it can belong to *some* minimum spanning tree (MST) of the graph — not necessarily the one a particular algorithm picks when there are ties.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains three integers `a b w`: an edge between nodes `a` and `b` with weight `w`. The graph is connected and simple.

**Output**

For each edge in input order, print `YES` if the edge can be included in a minimum spanning tree, otherwise print `NO`. Each answer on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ w ≤ 10^9
