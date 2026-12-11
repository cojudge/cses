## Approach

Expanding the pyramid, the top equals the sum over `i` of `C(n−1, i) · a[i]` (0-indexed), taken over xor. Since `x xor x = 0`, only the parity of each binomial coefficient matters. By Lucas's theorem `C(m, i)` is odd exactly when every set bit of `i` is also set in `m`, i.e. `i & m == i`. So the answer is the xor of all `a[i]` with `i & (n−1) == i`; no simulation of the `O(n²)` pyramid is needed.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    values = data[1:n + 1]
    height = n - 1
    top = 0
    for i in range(n):
        # C(height, i) is odd iff i is a bitwise subset of height (Lucas)
        if i & height == i:
            top ^= int(values[i])
    sys.stdout.write(f'{top}\n')


main()
```
