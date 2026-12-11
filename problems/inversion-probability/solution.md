## Approach

By linearity of expectation the expected number of inversions is the sum over all pairs `i < j` of the probability that `x[i] > x[j]`. The two values are independent and uniform, so for a pair with limits `r[i]` and `r[j]` the probability is the number of value pairs `(u, v)` with `u > v` divided by `r[i] * r[j]`; fixing `v` gives `max(0, r[i] - v)` choices for `u`, which is summed directly.

## Complexity Analysis

- **Time Complexity:** O(n^2 · max r) = O(n^2 · 100)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    r = [int(x) for x in data[1:1 + n]]

    # Linearity of expectation over the pairs (i, j) with i < j: each
    # pair contributes P(x_i > x_j). For fixed limits ri, rj the number
    # of favourable value pairs (u, v) is counted by summing over v:
    # u can be v+1 .. ri, giving max(0, ri - v) choices.
    expected = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            ri, rj = r[i], r[j]
            favourable = 0
            for v in range(1, rj + 1):
                if v < ri:
                    favourable += ri - v
            expected += favourable / (ri * rj)

    sys.stdout.write(f"{expected:.6f}\n")


main()
```
