## Approach

Write the zero-based coordinates from the corner as `(a, b)` with `a ≥ b`. The knight changes one coordinate by 2 and the other by 1 per move, so reaching the corner needs at least `ceil(a/2)` moves for the larger coordinate and at least `ceil((a+b)/3)` moves to cover both, and these bounds are attainable for all sufficiently large coordinates after fixing the parity: a knight alternates square color each move, so the number of moves must have the same parity as `a + b`. The handful of small exceptional cells next to the corner (`(0,0)`, `(1,0)`, `(1,1)`, `(2,2)` in sorted coordinates) are handled directly.

## Complexity Analysis

- **Time Complexity:** O(1) per query (a few arithmetic operations)
- **Space Complexity:** O(1)

## Implementation

```python
import sys


def knight_distance(x, y):
    # Zero-based coordinates from the corner (1, 1), sorted.
    a, b = x - 1, y - 1
    if b > a:
        a, b = b, a
    # Exceptional small cells next to the corner.
    if (a, b) == (0, 0):
        return 0
    if (a, b) == (1, 0):
        return 3
    if (a, b) == (1, 1):
        return 4
    if (a, b) == (2, 2):
        return 4
    # The larger coordinate needs at least ceil(a / 2) moves, and
    # covering both coordinates needs at least ceil((a + b) / 3);
    # the knight alternates square colour, so the parity of the
    # number of moves must match the parity of a + b.
    d = max((a + 1) // 2, (a + b + 2) // 3)
    if (d - (a + b)) % 2:
        d += 1
    return d


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        out.append(str(knight_distance(int(data[idx]), int(data[idx + 1]))))
        idx += 2
    sys.stdout.write("\n".join(out) + "\n")


main()
```
