## Approach

Handle the boundary first: the point lies on an edge exactly when its cross product with the edge is zero and it falls within the edge's coordinate ranges. For the remaining points, cast a horizontal ray to the right and count crossings with a half-open vertex rule (exactly one endpoint strictly above the point's `y`), which counts each polygon vertex once and also handles horizontal edges. The crossing abscissa is compared against the point's `x` by cross-multiplying the fraction — an exact integer comparison, flipping the inequality with the sign of the edge's `dy` — so no floating point is involved. An odd crossing count means inside, an even count outside.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(n)
