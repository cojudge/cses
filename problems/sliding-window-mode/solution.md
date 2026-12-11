## Approach

Compress the values and build a segment tree over them in which every leaf holds the value's count in the current window. Each internal node stores the winner of its range: the larger count, with ties going to the left child, which holds the smaller value. Sliding the window changes two counts (two point updates), and the root then holds the mode. Another approach groups values by frequency in sorted sets: the maximum frequency changes by at most one per step.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    x = [int(v) for v in data[2:2 + n]]
    values = sorted(set(x))
    index = {v: i for i, v in enumerate(values)}
    pos = [index[v] for v in x]

    # Segment tree over compressed values. Each node stores the best leaf of its range:
    # highest count, and among equal counts the leftmost (= smallest value).
    size = 1
    while size < len(values):
        size *= 2
    count = [0] * (2 * size)
    best = [0] * (2 * size)       # leaf index of the node's winner
    for i in range(size):
        best[size + i] = i

    def change(leaf, delta):
        node = size + leaf
        count[node] += delta
        node //= 2
        while node:
            left, right = 2 * node, 2 * node + 1
            if count[right] > count[left]:
                count[node], best[node] = count[right], best[right]
            else:  # ties go to the left child, i.e. the smaller value
                count[node], best[node] = count[left], best[left]
            node //= 2

    out = []
    for i in range(n):
        change(pos[i], 1)
        if i >= k:
            change(pos[i - k], -1)
        if i >= k - 1:
            out.append(values[best[1]])
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
```
