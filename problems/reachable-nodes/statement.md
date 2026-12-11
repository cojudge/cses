You are given a directed acyclic graph (DAG) with `n` nodes and `m` edges. For each node, calculate how many nodes can be reached from it by following directed edges, including the node itself.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: there is a directed edge from `a` to `b`.

**Output**

Print `n` integers, separated by spaces: for each node `1, 2, ..., n` in order, the number of nodes reachable from it (including itself).

**Constraints:**

- 1 ≤ n ≤ 5·10^4
- 1 ≤ m ≤ 10^5
