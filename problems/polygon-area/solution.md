## Approach

Use the shoelace formula: sum `x[i] * y[i+1] - x[i+1] * y[i]` over all edges (including the closing edge from the last vertex to the first). The absolute value of this sum is exactly twice the polygon's area — which is why the problem asks for `2a` — regardless of whether the vertices are listed clockwise or counterclockwise, and it works for concave polygons too. With coordinates up to 10^9 and up to 1000 vertices, the sum can reach about 10^21, so exact arbitrary-precision (or 128-bit) integer arithmetic is required.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    xs = data[1::2][:n]
    ys = data[2::2][:n]

    # Shoelace formula: sum over edges of x[i] * y[i+1] - x[i+1] * y[i].
    # Its absolute value is exactly twice the (signed) area's magnitude,
    # with no division or floating point needed. Python integers are
    # exact; the sum can reach about 10^21 at the given limits.
    doubled = 0
    for i in range(n):
        j = (i + 1) % n
        doubled += xs[i] * ys[j] - xs[j] * ys[i]

    sys.stdout.write(str(abs(doubled)) + '\n')


main()
```
