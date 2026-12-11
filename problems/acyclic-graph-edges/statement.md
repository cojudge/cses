You are given an undirected graph with `n` nodes and `m` edges. Choose a direction for every edge so that the resulting directed graph is acyclic (it contains no directed cycle).

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: an undirected edge between nodes `a` and `b`.

**Output**

Print `m` lines, each with two integers `a b` meaning the edge is directed from `a` to `b`. Every given edge must appear exactly once (in one direction or the other), and the resulting directed graph must be acyclic. Any valid orientation may be printed.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
