## Approach

The side of `p3` relative to the directed line `p1 -> p2` is the sign of the cross product `(p2 - p1) x (p3 - p1)`: positive means `p3` is to the left, negative to the right, and zero means it lies on the line. Coordinates up to 10^9 make the products reach about 4·10^18, overflowing 32-bit integers (and making floating-point slopes unreliable near zero), so exact integer arithmetic — arbitrary-precision integers, or 128-bit integers in fixed-width languages — is used and only the sign is needed.

## Complexity Analysis

- **Time Complexity:** O(t)
- **Space Complexity:** O(1) besides the input

## Implementation

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    t = data[0]
    out = []
    pos = 1
    for _ in range(t):
        x1, y1, x2, y2, x3, y3 = data[pos:pos + 6]
        pos += 6
        # Cross product of (p2 - p1) and (p3 - p1). Python integers are
        # exact at any size, which matters here: coordinates up to 10^9
        # make the products reach about 4 * 10^18.
        cross = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        if cross > 0:
            out.append('LEFT')
        elif cross < 0:
            out.append('RIGHT')
        else:
            out.append('TOUCH')
    sys.stdout.write('\n'.join(out) + ('\n' if out else ''))


main()
```
