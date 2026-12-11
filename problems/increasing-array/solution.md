## Approach

Process the array left to right while tracking the largest value so far. An element smaller than that maximum must be raised to it, costing `max − x` moves; otherwise it becomes the new maximum. Raising an element higher than needed never helps, so this greedy choice is optimal. The total can reach about 2·10^14.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n) for reading the input (O(1) extra)

## Implementation

```python
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    cur = int(data[1])
    moves = 0
    for t in data[2:n + 1]:
        x = int(t)
        if x < cur:
            moves += cur - x
        else:
            cur = x
    print(moves)

main()
```
