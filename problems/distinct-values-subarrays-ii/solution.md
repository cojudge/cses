## Approach

For each right end `r`, the set of left ends giving at most `k` distinct values is a contiguous range `[left, r]`, and `left` never decreases as `r` grows. Maintain a window with counts per value; after adding `x[r]`, advance `left` while the window holds more than `k` distinct values, then add `r - left + 1` to the answer. The answer reaches about 2·10^10, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, limit = int(data[0]), int(data[1])
    values = data[2:2 + n]            # raw tokens work as keys: equal numbers have equal text

    in_window = {}                    # value -> occurrences inside the window
    left = 0
    total = 0
    for right in range(n):
        value = values[right]
        in_window[value] = in_window.get(value, 0) + 1
        while len(in_window) > limit:  # shrink until at most `limit` distinct values remain
            gone = values[left]
            in_window[gone] -= 1
            if in_window[gone] == 0:
                del in_window[gone]
            left += 1
        total += right - left + 1      # all windows ending at `right` and starting in [left, right]
    print(total)


main()
```
