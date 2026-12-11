## Approach

View each ball as a token that only moves one stair down per move, and pair up successive moves on the same token. A move from an odd stair `k` to `k-1` can always be mirrored in effect by the previous move that placed balls on `k`, so piles on odd-numbered stairs never change the outcome under optimal play. The game therefore reduces to Nim with heaps equal to the pile sizes on even-numbered stairs `2, 4, 6, ...`: the first player wins exactly when the xor of those piles is nonzero.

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
        for i in range(n):
            pile = int(next(values))
            # Stair number i+1. Balls only ever move one stair down, so
            # piles on odd stairs are determined by moves from even
            # stairs: the relevant Nim heaps are the even-numbered stairs.
            if i % 2 == 1:
                xor_sum ^= pile
        out.append("first" if xor_sum != 0 else "second")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
