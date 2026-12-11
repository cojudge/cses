You are given a directed graph with weighted edges (weights may be negative). Decide whether it contains a negative cycle, that is, a cycle whose total weight is below zero, and if so show one.

**Input**

- The first line contains `n` and `m`: the number of nodes and edges. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: an edge from `a` to `b` with weight `c`.

**Output**

If there is a negative cycle, print `YES` and then, on the next line, the nodes of one such cycle in order, starting and ending with the same node. If there are several negative cycles, print any of them.

If there is no negative cycle, print `NO`.

**Constraints:**

- 1 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ a, b ≤ n
- -10^9 ≤ c ≤ 10^9
