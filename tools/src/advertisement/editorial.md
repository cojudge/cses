## Approach

The advertisement is a rectangle fitting under the histogram silhouette, so for each board as the shortest board of a rectangle, the rectangle extends until it meets a strictly shorter board on each side. Scanning the heights with a monotone increasing stack (terminated by a zero-height sentinel) pops each board exactly when its right boundary is found; the board below the new stack top is its left boundary. The product of the popped board's height and that width is the widest rectangle of that height, and the maximum over all boards is the answer.

## Complexity Analysis

- **Time Complexity:** O(n) — each board is pushed and popped at most once
- **Space Complexity:** O(n)
