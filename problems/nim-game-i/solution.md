## Approach

This is the normal-play game of Nim, where a move reduces one heap and the player taking the last stick wins. By the Sprague-Grundy theory for Nim, a heap of size `x` has Grundy number `x`, and the xor of the Grundy numbers (`x1 xor ... xor xn`) is zero exactly in losing positions. So the first player wins if and only if the xor of all heap sizes is nonzero; no need to simulate any moves.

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
        xor_sum = 0
        for _ in range(n):
            xor_sum ^= int(next(values))
        # Normal Nim: the xor of all heap sizes decides the winner.
        out.append("first" if xor_sum != 0 else "second")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
