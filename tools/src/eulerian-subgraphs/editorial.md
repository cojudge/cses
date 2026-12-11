## Approach

Choosing edges so that every vertex has even degree is exactly choosing a vector in the cycle space of the graph over GF(2): edge subsets whose incidence sums vanish at every vertex. The cycle space has dimension `m - n + c`, where `c` is the number of connected components (isolated vertices count as components and contribute nothing), so the number of Eulerian subgraphs is `2^(m - n + c)`. A disjoint-set union finds the components, and the power of two is evaluated modulo `1000000007` by binary exponentiation.

## Complexity Analysis

- **Time Complexity:** O((n + m) α(n))
- **Space Complexity:** O(n)
