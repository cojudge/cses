## Approach

The advertisement is a rectangle fitting under the histogram silhouette, so for each board as the shortest board of a rectangle, the rectangle extends until it meets a strictly shorter board on each side. Scanning the heights with a monotone increasing stack (terminated by a zero-height sentinel) pops each board exactly when its right boundary is found; the board below the new stack top is its left boundary. The product of the popped board's height and that width is the widest rectangle of that height, and the maximum over all boards is the answer.

## Complexity Analysis

- **Time Complexity:** O(n) — each board is pushed and popped at most once
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    heights = [int(x) for x in data[1:1 + n]]

    # Largest rectangle in a histogram with a monotone increasing
    # stack (plus a zero-height sentinel board at the end). When a
    # board is popped by a shorter board, its height times the width
    # between the new stack top and the current board is the widest
    # rectangle having that board's height.
    best = 0
    stack = []
    for i in range(n + 1):
        cur = heights[i] if i < n else 0
        while stack and heights[stack[-1]] > cur:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            area = height * (i - left - 1)
            if area > best:
                best = area
        stack.append(i)

    sys.stdout.write(str(best) + "\n")


main()
```
