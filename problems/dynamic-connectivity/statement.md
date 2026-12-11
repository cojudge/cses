An undirected graph has `n` nodes and initially `m` edges. Then `k` events happen, each of one of two kinds:

- `1 a b`: a new edge is added between nodes `a` and `b`;
- `2 a b`: the existing edge between nodes `a` and `b` is removed.

Report the number of connected components before the first event and after every event.

**Input**

- The first line contains `n`, `m` and `k`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: an initial edge. There is at most one edge between any pair of nodes.
- Each of the next `k` lines contains an event `t a b`.

An edge is only added between nodes that are not currently joined by an edge, and only existing edges are removed.

**Output**

Print `k + 1` integers: the number of components initially and after each event.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m, k ≤ 10^5
- 1 ≤ a, b ≤ n
