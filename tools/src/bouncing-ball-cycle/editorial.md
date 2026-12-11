## Approach

Unfold the reflections: at step `s` the ball is at the diagonal point `(s, s)` of an infinite grid, folded back by the periods `2A` and `2B` where `A = n−1`, `B = m−1`. It returns to `(1,1)` with its initial direction after `lcm(2A, 2B)` steps. Over that span, interior cells are hit exactly four times, non-corner edge cells twice, and exactly two corners (among them the starting corner) once; counting the cells by these classes — with `g = gcd(A, B)`, `a = A/g`, `b = B/g`, and the parities of `a` and `b` determining the second visited corner — gives the closed form for the number of distinct visited cells.

## Complexity Analysis

- **Time Complexity:** O(log min(n, m)) per test case for the gcd
- **Space Complexity:** O(1)
