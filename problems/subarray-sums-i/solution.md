## Approach

Let `P[i]` be the prefix sum of the first `i` elements. A subarray `(j, i]` has sum `x` exactly when `P[i] - P[j] = x`. Scan left to right, keeping counts of earlier prefix sums (including the empty prefix `0`, which is needed for subarrays starting at the first element), and add the count of `P[i] - x` at each step. Because all values are positive, the two-pointer technique works as well, and the Java reference uses it.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    seen = Counter({0: 1})          # prefix sums seen so far; the empty prefix has sum 0
    prefix = 0
    count = 0
    for i in range(n):
        prefix += int(data[2 + i])
        count += seen[prefix - target]   # a subarray ends here for every earlier prefix = prefix - target
        seen[prefix] += 1
    print(count)


main()
```
