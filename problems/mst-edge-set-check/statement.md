You are given a connected undirected weighted graph with `n` nodes and `m` edges, numbered `1, ..., m` in input order. Then `q` edge sets are given. For each set, determine whether all of its edges can be included simultaneously in a minimum spanning tree (MST) of the graph.

**Input**

- The first line contains `n`, `m` and `q`.
- Each of the next `m` lines contains three integers `a b w`: an edge between nodes `a` and `b` with weight `w`. The graph is connected and simple.
- Then, for each of the `q` sets: a line with its size, followed by a line containing its edge numbers (the line may be empty for a set of size 0). The total number of edges over all sets is at most `m`.

**Output**

For each set, print `YES` if all of its edges can be included in a minimum spanning tree, otherwise print `NO`, each on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ w ≤ 10^9
