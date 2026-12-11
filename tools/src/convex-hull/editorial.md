## Approach

Sort the points lexicographically and build the convex hull with the monotone chain algorithm: a left-to-right pass forms the lower chain and a right-to-left pass the upper chain, popping the last point whenever it would make a strict right turn. Because points exactly on a hull edge (cross product zero) are *kept* rather than popped, all points lying on the hull boundary — not just its corners — are reported. Concatenating the two chains (dropping the duplicated endpoints) gives every hull point. Cross products are evaluated in exact integer arithmetic, since coordinate differences up to 2·10^9 yield products of about 4·10^18.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
