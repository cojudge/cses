You are given an undirected graph with `n` nodes and `m` edges. Determine its *girth*: the length of the shortest cycle in the graph. If the graph has no cycles, print `-1`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: an undirected edge between nodes `a` and `b`. There is at most one edge between any pair of nodes.

**Output**

Print one integer: the girth of the graph, or `-1` if there are no cycles.

**Constraints:**

- 1 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ a, b ≤ n
