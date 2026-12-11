A campground is a grid where some squares hold a reserved campsite and others are free. The distance between squares `(x1, y1)` and `(x2, y2)` is the Manhattan distance `|x1-x2| + |y1-y2|`. For each free campsite, find its distance to the nearest reserved campsite.

**Input**

- The first line contains `n` and `m`: the numbers of reserved and free campsites.
- The next `n` lines give the reserved campsites as `x y`.
- The next `m` lines give the free campsites as `x y`.
- Every square contains at most one campsite.

**Output**

Print `m` integers: the distances from each free campsite to its nearest reserved campsite, in the input order.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 1 ≤ x, y ≤ 10^6
