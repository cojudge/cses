## Approach

Each wish forces its two children to pick the same attraction, so all children in one connected component of the wish graph must visit the same attraction. The groups are therefore exactly the connected components, and the number visiting Korkeasaari in any valid assignment is a sum of sizes of a subfamily of these components. Computing the subset sums of the component sizes with a bitset (shifting and OR-ing the bitset by each component size) marks precisely the achievable totals, which are output as a bit string.

## Complexity Analysis

- **Time Complexity:** O(n alpha(n) + m alpha(n)) for union-find plus O(n^2 / wordsize) bitset shifts in the worst case
- **Space Complexity:** O(n)
