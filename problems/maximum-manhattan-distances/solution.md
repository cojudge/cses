## Approach

For two points, `|dx| + |dy|` is attained by one of the sign combinations `±(x+y)` and `±(x-y)` (choose the signs to match those of `dx` and `dy`), so the largest Manhattan distance over all pairs equals the larger of the ranges of `x + y` and `x - y` over the inserted points. Points only ever get added, so the four extremes (minimum and maximum of each quantity) are maintained incrementally and the diameter after each insertion is `max(maxSum - minSum, maxDiff - minDiff)`. All values fit comfortably in 64-bit integers (differences reach 4·10^9).

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(1) besides the input

## Implementation

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]

    # For any two points, |dx| + |dy| equals the larger of the absolute
    # differences of (x + y) and of (x - y) for the pair achieving it:
    # choosing the signs of dx and dy appropriately shows the Manhattan
    # diameter of the set is max(range of x + y, range of x - y). Only the
    # running minima and maxima of both quantities are needed, and they
    # only grow as points are added.
    min_sum = max_sum = min_diff = max_diff = None
    out = []
    pos = 1
    for _ in range(n):
        x, y = data[pos], data[pos + 1]
        pos += 2
        s = x + y
        d = x - y
        if min_sum is None:
            min_sum = max_sum = s
            min_diff = max_diff = d
        else:
            min_sum = min(min_sum, s)
            max_sum = max(max_sum, s)
            min_diff = min(min_diff, d)
            max_diff = max(max_diff, d)
        out.append(str(max(max_sum - min_sum, max_diff - min_diff)))

    sys.stdout.write('\n'.join(out) + ('\n' if out else ''))


main()
```
