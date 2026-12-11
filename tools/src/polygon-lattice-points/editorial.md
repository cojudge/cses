## Approach

Apply Pick's theorem, `area = I + B / 2 - 1`, where `I` is the number of interior lattice points and `B` the number on the boundary, and rearrange to `I = (2 * area - B) / 2 + 1`. The doubled area comes from the shoelace formula. On an edge from `(x1, y1)` to `(x2, y2)`, exactly `gcd(|dx|, |dy|)` lattice steps lie along the edge, each contributing one new boundary point in a half-open count, so summing the gcds over all edges gives `B`. The doubled area can reach about 10^23, so 128-bit (or arbitrary-precision) integers are used.

## Complexity Analysis

- **Time Complexity:** O(n log C) for the gcd computations, C ≤ 2·10^9
- **Space Complexity:** O(n)
