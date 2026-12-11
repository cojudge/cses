## Approach

The total reward is `sum(d[i]) - sum(f[i])`, and the deadlines do not depend on the order, so we must minimise the sum of finishing times. The classic rule (shortest processing time first) does that: swapping two adjacent tasks where the longer comes first strictly lowers the sum. Deadlines are irrelevant for the order. The result can be negative and reaches about 2·10^17 in magnitude for the sum of finishing times, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    durations = sorted(int(v) for v in data[1:1 + 2 * n:2])
    deadline_sum = sum(int(v) for v in data[2:2 + 2 * n:2])

    clock = 0
    total_finish = 0
    for duration in durations:       # shortest job first minimises the sum of finishing times
        clock += duration
        total_finish += clock
    print(deadline_sum - total_finish)


main()
```
