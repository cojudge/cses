## Approach

For each right end `i`, let `start` be the smallest left end such that `x[start..i]` has distinct values. Then exactly `i - start + 1` subarrays end at `i` are valid, and `start` never decreases as `i` grows. Keep the last position of every value; when `x[i]` occurred at `p >= start`, set `start = p + 1`. Forgetting the `p >= start` check lets `start` move backwards and overcounts. The total reaches about 2·10^10, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    last_seen = {}
    window_start = 0
    total = 0
    for i in range(n):
        value = data[1 + i]
        previous = last_seen.get(value)
        if previous is not None and previous >= window_start:
            window_start = previous + 1
        last_seen[value] = i
        total += i - window_start + 1      # every start in [window_start, i] works
    print(total)


main()
```
