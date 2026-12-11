## Approach

Every customer produces two events: +1 at the arrival time and -1 at the leaving time. Sort all events by time and sweep through them, keeping the number of customers currently present; the maximum value seen is the answer. Because all times are distinct there are no ties to order.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    events = []
    for i in range(n):
        arrive = int(data[1 + 2 * i])
        leave = int(data[2 + 2 * i])
        events.append((arrive, 1))
        events.append((leave, -1))
    events.sort()

    present = best = 0
    for _, change in events:
        present += change
        best = max(best, present)
    print(best)


main()
```
