## Approach

A window of `k` elements cannot contain all of `0..k`, so its mex is at most `k` and larger values can be ignored. Keep a count for each value in `0..k` and a min-heap of values that may be missing. When a value's count drops to 0 it is pushed onto the heap. To answer, pop heap entries whose count is positive again (lazy deletion) until the top is truly missing; that top is the mex. A value can be pushed once per time it leaves the window, so the total heap work is O(n log n).

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
import heapq


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    # A window has k elements, so its mex is at most k: values above k never matter.
    x = [min(int(v), k + 1) for v in data[2:2 + n]]
    count = [0] * (k + 2)
    missing = list(range(k + 1))  # heap of candidate missing values (may contain stale entries)
    out = []
    for i in range(n):
        count[x[i]] += 1
        if i >= k:
            old = x[i - k]
            count[old] -= 1
            if count[old] == 0 and old <= k:
                heapq.heappush(missing, old)
        if i >= k - 1:
            # Lazy deletion: discard heap entries that are present in the window again.
            while count[missing[0]]:
                heapq.heappop(missing)
            out.append(missing[0])
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
```
