## Approach

A length `p` is a period exactly when the character `p` positions earlier always matches, which is the same as the prefix and suffix of length `n-p` being equal — that is, `n-p` is a border length of the whole string (with border `0` giving the trivial period `n`). Compute the prefix function `pi` in linear time; `pi[n-1]` is the longest border, and following `pi` links from it visits all borders from large to small, so `n` minus each border yields every period length in increasing order.

## Complexity Analysis

- **Time Complexity:** O(n) for the prefix function and the border walk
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

    # pi[i] = length of the longest proper border of the prefix s[:i+1].
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j

    # A length p is a period exactly when n - p is a border length of
    # the whole string (border 0 corresponds to p = n). Following pi
    # links from pi[n-1] visits every border from large to small, so
    # the periods n - border come out in increasing order.
    periods = []
    length = pi[-1] if n else 0
    while length > 0:
        periods.append(n - length)
        length = pi[length - 1]
    periods.append(n)

    sys.stdout.write(' '.join(map(str, periods)) + '\n')


main()
```
