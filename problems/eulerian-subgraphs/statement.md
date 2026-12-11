You are given an undirected graph with `n` nodes and `m` edges. A *subgraph* keeps all nodes of the original graph and chooses a subset of its edges. A subgraph is *Eulerian* when every node has even degree inside it (isolated nodes, with degree 0, are fine).

Count the Eulerian subgraphs, modulo `1000000007`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`. There is at most one edge between any two nodes, and no edge connects a node to itself.

**Output**

Print the number of Eulerian subgraphs modulo `1000000007`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
