## Approach

Filling, emptying, and pouring only ever move multiples of `gcd(a, b)` of water, so a reachable amount in container A must be such a multiple and at most `a`. Conversely, Bézout's identity expresses `gcd(a, b)` as an integer combination of `a` and `b`, and the standard pouring routine realizes every multiple of the gcd up to the capacity of A, so both conditions together are also sufficient.

## Complexity Analysis

- **Time Complexity:** O(log min(a, b)) per test case for the gcd
- **Space Complexity:** O(1)

## Implementation

```python
import sys
from math import gcd


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        a, b, x = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        # Every reachable amount in container A is a multiple of
        # gcd(a, b), and by Bézout's identity the extended Euclidean
        # pouring routine realizes every multiple of gcd(a, b) that
        # fits in A.
        out.append('YES' if x <= a and x % gcd(a, b) == 0 else 'NO')
    sys.stdout.write("\n".join(out) + "\n")


main()
```
