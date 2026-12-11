## Approach

The Erdős–Szekeres theorem says every permutation of more than `k²` numbers has an increasing or a decreasing subsequence of length `k + 1`, so the answer is `IMPOSSIBLE` when `n > k²`. Otherwise, cut the values into blocks of `k` consecutive numbers, the first block being the largest values `n−k+1..n`. Write each block in increasing order and the blocks one after another. An increasing subsequence cannot use two blocks, because later blocks hold smaller values, so the longest one is a full block of length `k`; a full block exists because `n ≥ k`. A decreasing subsequence takes at most one element per block, so its length is the number of blocks `⌈n/k⌉ ≤ k`. The longest monotone subsequence therefore has exactly `k` elements.

## Complexity Analysis

- **Time Complexity:** O(n) per test
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def build(n, k):
    if k * k < n:
        return 'IMPOSSIBLE'  # Erdős–Szekeres: a longer monotone subsequence must exist
    result = []
    high = n
    while high >= 1:
        low = max(1, high - k + 1)
        result.extend(range(low, high + 1))  # increasing block, blocks go from large to small
        high = low - 1
    return ' '.join(map(str, result))


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    lines = [build(data[1 + 2 * i], data[2 + 2 * i]) for i in range(t)]
    sys.stdout.write('\n'.join(lines) + '\n')


main()
```
