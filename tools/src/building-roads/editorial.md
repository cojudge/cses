## Approach

Each new road can merge at most two connected components, so with `c` components at least `c − 1` roads are needed, and `c − 1` suffice: pick one city from every component and connect them in a chain. Find the components with an iterative DFS/BFS (or union-find) and output the chain.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
