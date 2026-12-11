## Approach

Compute the four orientation signs from cross products. In the general case the segments intersect exactly when the endpoints of each segment lie on opposite sides of the line through the other segment (`o1 != o2` and `o3 != o4`). Collinear configurations (an orientation of zero, meaning an endpoint lies on the other segment's line) are handled separately by checking that the endpoint also falls within the other segment's coordinate ranges. All predicates are exact integer cross products — differences reach 2·10^9 and products about 4·10^18, so 128-bit (or arbitrary-precision) integers are used rather than floating point.

## Complexity Analysis

- **Time Complexity:** O(t)
- **Space Complexity:** O(1) besides the input
