## Approach

Slide the window and keep how many times each value occurs in it (a hash map, or an array after coordinate compression). The number of distinct values only changes when a count goes from 0 to 1 (a new value enters) or from 1 to 0 (the last copy leaves), so each step is O(1). Recomputing a set for every window costs O(n·k) and is too slow.

## Complexity Analysis

- **Time Complexity:** O(n) expected (O(n log n) with sorting-based compression)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    x = data[2:2 + n]  # values are only compared, so the raw tokens work as keys
    count = {}
    distinct = 0
    out = []
    for i in range(n):
        v = x[i]
        count[v] = count.get(v, 0) + 1
        if count[v] == 1:
            distinct += 1
        if i >= k:
            old = x[i - k]
            count[old] -= 1
            if count[old] == 0:
                distinct -= 1
        if i >= k - 1:
            out.append(distinct)
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
```
