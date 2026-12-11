## Approach

With prefix sums `P[0..n]`, the subarray `(j, i]` has sum divisible by `n` iff `P[i] ≡ P[j] (mod n)`. Count how many prefixes (including the empty one) fall into each remainder class `c`; each class contributes `c(c-1)/2` subarrays. Remainders must be normalised to `0..n-1`: in languages whose `%` can return negative values, use `((p % n) + n) % n`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    remainders = Counter({0: 1})      # remainders of prefix sums, empty prefix included
    prefix = 0
    for i in range(n):
        prefix = (prefix + int(data[1 + i])) % n      # Python's % is already non-negative
        remainders[prefix] += 1
    # every pair of prefixes with equal remainder delimits one valid subarray
    print(sum(c * (c - 1) // 2 for c in remainders.values()))


main()
```
