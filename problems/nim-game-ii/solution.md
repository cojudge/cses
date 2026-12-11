## Approach

For a single heap, removing 1, 2, or 3 sticks reaches the three preceding Grundy numbers, whose mex repeats with period 4: the Grundy number of a heap of size `x` is `x mod 4`. The disjunctive sum of independent heaps is losing exactly when the xor of the Grundy numbers is zero (Sprague-Grundy theory for impartial games), so the first player wins exactly when `x1 mod 4 xor ... xor xn mod 4` is nonzero.

## Complexity Analysis

- **Time Complexity:** O(sum of n) over all test cases
- **Space Complexity:** O(1) besides input and output buffers

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    values = iter(data)
    t = int(next(values))
    out = []
    for _ in range(t):
        n = int(next(values))
        xorsum = 0
        for _ in range(n):
            # A single heap from which 1, 2, or 3 sticks may be removed
            # has Grundy numbers 0, 1, 2, 3 repeating with period 4
            # (the mex of the previous three distinct values), so a heap
            # of size x contributes x mod 4.
            xorsum ^= int(next(values)) % 4
        out.append("first" if xorsum != 0 else "second")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
