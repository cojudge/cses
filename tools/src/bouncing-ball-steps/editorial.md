## Approach

The row and column coordinates move independently, each bouncing with period `2(size−1)`: after `s` steps the reduced phase `s mod 2(size−1)` gives the position directly. A direction change occurs exactly at steps where the ball is at a row or column border, which per coordinate happen twice per period; counting those hits over `k` steps is a division plus a remainder check. A corner step hits both borders at once but is a single direction change, so subtract the corner steps, counted by the Chinese remainder theorem over the four combinations of border phases modulo `lcm(2(n−1), 2(m−1))`.

## Complexity Analysis

- **Time Complexity:** O(log min(n, m)) per test case for the gcd
- **Space Complexity:** O(1)
