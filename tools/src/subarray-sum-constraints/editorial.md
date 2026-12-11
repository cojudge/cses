## Approach

Introduce prefix sums `p[0] = 0`, `p[i] = x[1] + ... + x[i]`. A constraint `x[l] + ... + x[r] = s` becomes the difference constraint `p[r] - p[l-1] = s` between two prefix variables. All such constraints are maintained with a weighted disjoint-set union storing potentials relative to component roots: uniting two components checks consistency (contradictory cycles mean no solution) and otherwise fixes the relative offset. Afterwards each component is pinned by choosing its constant greedily in index order (when a new component first appears at position `i`, set its offset so `x[i] = 0`), with `p[0]`'s component fixed by `p[0] = 0`; differences `x[i] = p[i] - p[i-1]` then satisfy every constraint and stay within bounds because each potential is a signed sum of at most `n` constraint values.

## Complexity Analysis

- **Time Complexity:** O((n + m) α(n))
- **Space Complexity:** O(n + m)
