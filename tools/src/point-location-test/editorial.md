## Approach

The side of `p3` relative to the directed line `p1 -> p2` is the sign of the cross product `(p2 - p1) x (p3 - p1)`: positive means `p3` is to the left, negative to the right, and zero means it lies on the line. Coordinates up to 10^9 make the products reach about 4·10^18, overflowing 32-bit integers (and making floating-point slopes unreliable near zero), so exact integer arithmetic — arbitrary-precision integers, or 128-bit integers in fixed-width languages — is used and only the sign is needed.

## Complexity Analysis

- **Time Complexity:** O(t)
- **Space Complexity:** O(1) besides the input
