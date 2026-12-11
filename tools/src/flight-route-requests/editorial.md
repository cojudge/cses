## Approach

The requests form a directed graph, and the flights to add must realize at least its reachability relation with as few edges as possible — a minimum equivalent graph. Contract strongly connected components (Kosaraju's algorithm, iterative): a component of size `s > 1` needs exactly `s` flights arranged in a directed cycle, and a singleton needs none. Between components, the condensation is a DAG and only its cover edges (the transitive reduction) are needed: an edge `u -> v` is redundant exactly when `v` is reachable from `u` through a different successor. Reachable sets are computed as bitsets in reverse topological order — an edge is redundant when at least two successor reachable sets contain its head — and each bitset is freed after its last predecessor has been processed.

## Complexity Analysis

- **Time Complexity:** O(n + m) for the components, plus O(m · C / 64) word operations for the transitive reduction
- **Space Complexity:** O(n + m) plus the live frontier of bitsets
