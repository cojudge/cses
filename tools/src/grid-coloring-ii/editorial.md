## Approach

Each cell chooses between its two allowed colors (all except the original), encoded by one boolean variable. For every pair of adjacent cells and every color both may use, forbid the combination where both take that color: a binary clause over the two variables. The resulting 2-SAT instance is solved with Kosaraju's strongly-connected-components algorithm on the implication graph (literal `2v`/`2v+1` for false/true, negation by xor with 1); unsatisfiability means the instance is impossible, and a satisfying assignment gives a valid recoloring.

## Complexity Analysis

- **Time Complexity:** O(nm) for building the implication graph and running the two SCC passes
- **Space Complexity:** O(nm)
