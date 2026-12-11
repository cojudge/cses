## Approach

Simulate the circle with a queue. Move the front child to the back (they are skipped) and then remove the new front child and record it. When only one child remains, the move puts them back at the front and the removal takes them, which is exactly the required behaviour. Each child is moved and removed a bounded number of times, so the simulation is linear.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from collections import deque


def main():
    n = int(sys.stdin.buffer.read())
    circle = deque(range(1, n + 1))
    order = []
    while circle:
        circle.rotate(-1)             # the first child is skipped and moves to the back
        order.append(circle.popleft())  # the next child leaves (a lone child leaves right away)
    print(' '.join(map(str, order)))


main()
```
