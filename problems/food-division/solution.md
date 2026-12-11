## Approach

Let `d[i] = a[i] - b[i]` be child `i`'s surplus (negative means the child still needs food), whose total is zero. Let `C` be the net flow of food across the edge from child `n` to child `1`. Conservation at each child then forces the net flow across the edge after child `i` to be `C` plus the prefix sum of `d` up to `i`, and the total number of steps equals the sum of absolute values of these flows (each unit crossing an edge is one step). Minimising that sum over the integer `C` is achieved by choosing `-C` as a median of the prefix sums, giving the sum of absolute deviations from the median.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting the prefix sums
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    b = [int(x) for x in data[1 + n:1 + 2 * n]]

    # Let d[i] = a[i] - b[i] be child i's surplus. If C is the net flow
    # across the edge from child n back to child 1, conservation at
    # each child forces the flow across the edge after child i to be
    # C plus the prefix sum of d up to i. The total number of steps is
    # the sum of absolute flows, minimised by choosing C as minus a
    # median of the prefix sums.
    prefs = []
    running = 0
    for i in range(n):
        running += a[i] - b[i]
        prefs.append(running)

    median = sorted(prefs)[n // 2]
    answer = sum(abs(p - median) for p in prefs)
    sys.stdout.write(str(answer) + "\n")


main()
```
