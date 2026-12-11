## Approach

Keep the window's elements in a Fenwick tree of counts over compressed values. When the leftmost element leaves, it takes away one inversion for every smaller element still in the window (they were all to its right). When a new element joins on the right, it adds one inversion for every strictly larger element already in the window. Both are prefix-count queries, so each step costs O(log n). The first window is built the same way, by adding its elements one by one. Counts reach about `k²/2 ≈ 2·10^10`, beyond 32 bits.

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
    rank = {v: i + 1 for i, v in enumerate(sorted(set(x)))}
    r = [rank[v] for v in x]
    m = len(rank)
    tree = [0] * (m + 1)

    def add(i, delta):
        while i <= m:
            tree[i] += delta
            i += i & -i

    def at_most(i):
        """Number of window elements with rank <= i."""
        total = 0
        while i > 0:
            total += tree[i]
            i -= i & -i
        return total

    inversions = 0
    out = []
    for i in range(n):
        # The new element is rightmost: it forms an inversion with every larger element before it.
        in_window = min(i, k)
        if i >= k:
            # Remove the leftmost element first: it was inverted with every smaller element after it.
            old = r[i - k]
            add(old, -1)
            inversions -= at_most(old - 1)
            in_window = k - 1
        inversions += in_window - at_most(r[i])
        add(r[i], 1)
        if i >= k - 1:
            out.append(inversions)
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
```
