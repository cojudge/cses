## Approach

Compute the prefix function `pi`, where `pi[i]` is the length of the longest proper border of the prefix ending at `i`, in one linear scan: on a mismatch, fall back to `pi[j - 1]` and retry. The value `pi[n - 1]` is the longest border of the whole string, and every shorter border is itself a border of that longest border. Following `pi` links from `pi[n - 1]` down to `0` therefore enumerates all border lengths (in decreasing order, so reverse them for the output). The chain can be `n - 1` links long, for example for a string of one repeated character.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    s = tokens[0]
    n = len(s)

    # pi[i] = length of the longest proper border of the prefix s[:i + 1].
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j

    # pi[n - 1] is the longest border of the whole string. Every other
    # border is a border of that longest one, so following pi links from
    # pi[n - 1] visits all border lengths from large to small.
    borders = []
    length = pi[-1] if n else 0
    while length > 0:
        borders.append(length)
        length = pi[length - 1]

    borders.reverse()
    sys.stdout.write(' '.join(map(str, borders)) + '\n')


main()
```
