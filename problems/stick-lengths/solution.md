## Approach

The sum of absolute differences `|p[i] - t|` is minimised when `t` is a median of the lengths: moving `t` past the median shifts at least half of the terms the wrong way. Sort, take the middle element and add up the distances to it. Using the mean instead is a common mistake. The total can reach about 10^14, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    lengths = sorted(map(int, data[1:1 + n]))
    median = lengths[n // 2]
    print(sum(abs(length - median) for length in lengths))


main()
```
