## Approach

Each topping is a boolean variable and each family member gives a clause `(p ∨ q)` of two literals, so this is 2-SAT. Build the implication graph on `2m` literals with edges `¬p → q` and `¬q → p` for every clause, and find its strongly connected components. The formula is unsatisfiable exactly when some `x` and `¬x` lie in the same component. Otherwise, set each variable to the literal whose component comes later in a topological order of the condensation; this never makes an implication go from true to false. With Kosaraju, the second pass discovers components in topological order, so "later" simply means a larger component index.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
