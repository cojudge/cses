## Approach

Use the shoelace formula: sum `x[i] * y[i+1] - x[i+1] * y[i]` over all edges (including the closing edge from the last vertex to the first). The absolute value of this sum is exactly twice the polygon's area — which is why the problem asks for `2a` — regardless of whether the vertices are listed clockwise or counterclockwise, and it works for concave polygons too. With coordinates up to 10^9 and up to 1000 vertices, the sum can reach about 10^21, so exact arbitrary-precision (or 128-bit) integer arithmetic is required.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
