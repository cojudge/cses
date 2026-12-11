## Approach

Swap the order of summation: instead of summing the number of distinct values over all subarrays, sum over each distinct value `v` the number of subarrays containing `v` at least once. For a fixed `v`, the subarrays avoiding it are exactly the subarrays inside the gaps between consecutive occurrences of `v` (including the two end gaps), contributing `gap·(gap+1)/2` each. Subtracting this avoidance count, summed over all values with a hash map of last occurrence positions, from `(number of distinct values) × (total number of subarrays)` gives the answer.

## Complexity Analysis

- **Time Complexity:** O(n) expected time for the scan and hash-map updates
- **Space Complexity:** O(number of distinct values)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]

    # The answer sums d(a, b) over all subarrays. Swap the summation
    # by value: each distinct value v contributes the number of
    # subarrays containing v at least once. Those are all subarrays
    # minus the subarrays avoiding v, which lie inside the gaps
    # between consecutive occurrences of v (plus the two end gaps).
    last_pos = {}
    avoiding = 0
    for i, x in enumerate(xs):
        if x in last_pos:
            gap = i - last_pos[x] - 1
        else:
            gap = i  # elements before the first occurrence
        avoiding += gap * (gap + 1) // 2
        last_pos[x] = i
    for pos in last_pos.values():
        gap = n - 1 - pos
        avoiding += gap * (gap + 1) // 2

    total_subarrays = n * (n + 1) // 2
    answer = len(last_pos) * total_subarrays - avoiding
    sys.stdout.write(str(answer) + "\n")


main()
```
