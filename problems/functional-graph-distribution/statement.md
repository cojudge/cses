A functional graph is a directed graph in which every node has exactly one outgoing edge (self-loops are allowed). Its components are the connected components of the underlying undirected graph.

For every `k = 1, 2, ..., n`, count the functional graphs on the labelled nodes `1, 2, ..., n` that have exactly `k` components.

**Input**

A single line with the integer `n`.

**Output**

`n` lines: for each `k = 1, 2, ..., n`, the number of functional graphs with `k` components, modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 5000
