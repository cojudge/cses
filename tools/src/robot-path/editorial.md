## Approach

"Some point is visited twice during the first `k` commands" is monotone in `k`, so binary search for the first command `k` during which the robot reaches an old point. To test a prefix, view the moves as axis-parallel segments. Consecutive segments always share a turning point, so double all coordinates and cut the last half unit off every segment except the last one. Then two segments intersect exactly when the robot really revisits a lattice point; all intersections of integer axis-parallel segments happen at lattice points. Detecting any intersection among closed axis-parallel segments takes three checks:
- after sorting horizontal segments by `(y, x1)`, overlaps on a common line appear between neighbours;
- the same holds for vertical segments;
- a sweep over `x` with a Fenwick tree over the active horizontal `y` values finds horizontal/vertical crossings.

Once `k` is known, walk along command `k`: every earlier segment hits it in an interval of distances. The robot stops at the smallest positive distance in any of them, and the answer adds the lengths of the first `k − 1` commands. Coordinates reach `10^11`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log² n)
- **Space Complexity:** O(n)
