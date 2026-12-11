## Approach

Unfold the reflections: at step `s` the ball is at the diagonal point `(s, s)` of an infinite grid, folded back by the periods `2A` and `2B` where `A = n−1`, `B = m−1`. It returns to `(1,1)` with its initial direction after `lcm(2A, 2B)` steps. Over that span, interior cells are hit exactly four times, non-corner edge cells twice, and exactly two corners (among them the starting corner) once; counting the cells by these classes — with `g = gcd(A, B)`, `a = A/g`, `b = B/g`, and the parities of `a` and `b` determining the second visited corner — gives the closed form for the number of distinct visited cells.

## Complexity Analysis

- **Time Complexity:** O(log min(n, m)) per test case for the gcd
- **Space Complexity:** O(1)

## Implementation

```python
import sys
from math import gcd


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        n, m = int(data[idx]), int(data[idx + 1])
        idx += 2
        A, B = n - 1, m - 1
        g = gcd(A, B)
        a, b = A // g, B // g

        # Unfold the reflections: at step s the ball follows the
        # diagonal point (s, s), folded back with periods 2A and 2B.
        # It is back at the start with its initial direction after
        # lcm(2A, 2B) steps. In that span each interior cell is hit
        # four times, each non-corner edge cell twice, and exactly
        # two corners once, which leads to the closed form below for
        # the number of distinct visited cells (a = A/g, b = B/g are
        # coprime).
        steps = 2 * a * B
        pa, pb = a % 2, b % 2
        visited = (
            a * b * g
            - (a - 1) * (b - 1) // 2
            - (g - 1)
            - g * pa * pb
            + g * pa
            + g * pb
        )
        out.append(f"{steps} {visited}")
    sys.stdout.write("\n".join(out) + "\n")


main()
```
