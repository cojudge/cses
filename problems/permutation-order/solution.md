## Approach

Work with 0-based ranks. Permutations of `n` elements that start with the same value form consecutive blocks of `(n−1)!`. So the first element of the permutation with rank `r` is the `⌊r / (n−1)!⌋`-th smallest unused value, and the rest is the permutation of the remaining values with rank `r mod (n−1)!`; repeat. In the other direction, the rank is `Σ c_i · (n−1−i)!`, where `c_i` is the number of unused values smaller than the `i`-th element. Since `20! ≈ 2.4·10^18` fits in a signed 64-bit integer, no big numbers are needed (Python handles them anyway). Remember to convert between 1-based `k` and 0-based ranks.

## Complexity Analysis

- **Time Complexity:** O(t · n²)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from math import factorial


def kth_permutation(n, k):
    """k-th (1-based) permutation of 1..n in lexicographic order."""
    rank = k - 1
    remaining = list(range(1, n + 1))
    result = []
    for length in range(n, 0, -1):
        block = factorial(length - 1)   # permutations sharing the same first element
        index, rank = divmod(rank, block)
        result.append(remaining.pop(index))
    return result


def permutation_rank(perm):
    """1-based lexicographic position of perm among permutations of its values."""
    n = len(perm)
    remaining = sorted(perm)
    rank = 0
    for i, value in enumerate(perm):
        index = remaining.index(value)  # how many unused values are smaller
        rank += index * factorial(n - 1 - i)
        remaining.pop(index)
    return rank + 1


def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        kind, n = int(data[pos]), int(data[pos + 1])
        if kind == 1:
            out.append(' '.join(map(str, kth_permutation(n, int(data[pos + 2])))))
            pos += 3
        else:
            out.append(str(permutation_rank([int(v) for v in data[pos + 2:pos + 2 + n]])))
            pos += 2 + n
    sys.stdout.write('\n'.join(out) + '\n')


main()
```
