## Approach

A subarray `(j, i]` has sum `x` iff `P[i] - P[j] = x` for prefix sums `P`. Scan left to right with a hash map of how many times each earlier prefix sum occurred (starting with the empty prefix `0`) and add the count of `P[i] - x` at each step. Unlike the positive-only version, this needs no monotonicity, so negative values and zeros are fine. The answer can be as large as about 2·10^10, so use 64-bit integers outside Python.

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
    seen = Counter({0: 1})           # occurrences of each prefix sum so far (empty prefix included)
    prefix = 0
    count = 0
    for i in range(n):
        prefix += int(data[2 + i])
        count += seen[prefix - target]
        seen[prefix] += 1
    print(count)


main()
```
