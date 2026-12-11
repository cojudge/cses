## Approach

Greedily place every cube on the tower whose top is the smallest one that is still strictly larger than the cube; if there is none, start a new tower. Replacing that top by the cube keeps the list of tops sorted, so a binary search (`bisect_right`, because equal sizes may not be stacked) finds the position. The number of towers equals the length of the longest non-decreasing subsequence.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from bisect import bisect_right


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    tops = []                      # current top of every tower, sorted ascending
    for i in range(n):
        size = int(data[1 + i])
        # the tower with the smallest top that is strictly larger than the cube
        idx = bisect_right(tops, size)
        if idx == len(tops):
            tops.append(size)      # no tower can take it: start a new one
        else:
            tops[idx] = size
    print(len(tops))


main()
```
