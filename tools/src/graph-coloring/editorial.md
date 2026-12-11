## Approach

Each colour class of a proper colouring is an independent set, so we need to partition the nodes into the fewest independent sets. With `n ≤ 16` we can use dynamic programming over subsets. First mark every independent subset (a set is independent if removing one node leaves an independent set and that node has no neighbour in the rest). Then `colors[S]`, the minimum number of colours for the induced subgraph on `S`, is `1 + min colors[S \ I]` over independent sets `I ⊆ S`. Requiring `I` to contain the lowest node of `S` avoids trying the same partition in different orders. Enumerating all submasks of all masks costs `3^n ≈ 4.3·10^7` steps. Remember the chosen class for each mask and peel the classes off from the full set to recover an optimal colouring.

## Complexity Analysis

- **Time Complexity:** O(3^n)
- **Space Complexity:** O(2^n)
