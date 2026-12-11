## Approach

A subsequence has distinct values exactly when it uses at most one position from each group of equal values, and order is then determined by the positions. A value occurring `c` times therefore offers `c + 1` choices: skip it or take one of its `c` copies. Multiply these choices over all distinct values and subtract 1 to remove the empty subsequence, working modulo `10^9 + 7`.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from collections import Counter

MOD = 10**9 + 7


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    counts = Counter(data[1:1 + n])

    ways = 1
    for occurrences in counts.values():
        ways = ways * (occurrences + 1) % MOD
    print((ways - 1) % MOD)          # remove the empty subsequence


main()
```
