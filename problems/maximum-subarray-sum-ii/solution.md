## Approach

With prefix sums `P`, a subarray `(j, i]` has length `i - j` and sum `P[i] - P[j]`. For each end `i` we want the minimum `P[j]` with `i - b ≤ j ≤ i - a`. This window of `j` slides one step per `i`, so a monotonic deque (indices with increasing prefix values) maintains the minimum in amortised constant time: push the newly allowed index after popping larger values, and drop indices that have fallen out of the window. The answer is the best `P[i] - min` over all ends `i ≥ a`. Sums reach about 2·10^14, so 64-bit integers are needed outside Python.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, min_len, max_len = int(data[0]), int(data[1]), int(data[2])
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + int(data[3 + i])

    # candidates: start indices j with prefix[j] increasing; the front is the minimum in the window
    candidates = deque()
    best = None
    for end in range(min_len, n + 1):
        newest = end - min_len                  # start index that just became allowed
        while candidates and prefix[candidates[-1]] >= prefix[newest]:
            candidates.pop()
        candidates.append(newest)
        while candidates[0] < end - max_len:    # start would make the subarray too long
            candidates.popleft()
        value = prefix[end] - prefix[candidates[0]]
        if best is None or value > best:
            best = value
    print(best)


main()
```
