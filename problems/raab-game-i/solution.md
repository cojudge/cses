## Approach

Both players play cards summing to the same total, so if one player wins some rounds the other must win some too: it is impossible when exactly one of a, b is zero, or when a + b > n. Otherwise use the first k = a + b rounds for a shifted pairing: the first player plays 1..k in order, the second player plays a+1..k first (winning b rounds) and then 1..a (losing a rounds); all remaining cards are played against equal cards.

## Complexity Analysis

- **Time Complexity:** O(t · n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    out = []
    for i in range(t):
        n, a, b = data[1 + 3 * i: 4 + 3 * i]
        if a + b > n or (a == 0) != (b == 0):
            out.append("NO")
            continue
        k = a + b
        first = list(range(1, n + 1))
        second = list(range(a + 1, k + 1)) + list(range(1, a + 1)) + list(range(k + 1, n + 1))
        out.append("YES")
        out.append(' '.join(map(str, first)))
        out.append(' '.join(map(str, second)))
    sys.stdout.write('\n'.join(out) + '\n')

main()
```
