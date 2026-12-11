## Approach

Call a position *even* when every heap size is even; the empty position is even and losing. From an even position any move decrements a nonempty set of heaps, turning each of them odd, so every move leaves an even position. From a position that is not even, decrementing exactly the odd-sized heaps — a legal nonempty selection — restores an even position with fewer coins. By induction on the total number of coins, the even positions are precisely the losing ones, so the first player wins exactly when at least one heap size is odd.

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
        any_odd = False
        for _ in range(n):
            if int(next(values)) % 2 == 1:
                any_odd = True
        # Positions where every heap is even are exactly the losing
        # ones (see editorial.md), so an odd heap decides the game.
        out.append("first" if any_odd else "second")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
```
