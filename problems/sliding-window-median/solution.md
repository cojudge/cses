## Approach

The required median is the `⌈k/2⌉`-th smallest element of the window. Compress the values to ranks and keep the window in a Fenwick tree of counts: adding or removing an element is one point update, and the `⌈k/2⌉`-th smallest is found by descending the tree with binary lifting (take the largest prefix whose count is still below the target). An equivalent approach keeps two balanced multisets for the lower and upper halves. Note that for even `k` the smaller of the two middle elements is required.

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
    rank = {v: i + 1 for i, v in enumerate(values)}  # 1-based ranks for the Fenwick tree
    m = len(values)
    r = [rank[v] for v in x]
    tree = [0] * (m + 1)
    top = 1 << m.bit_length()

    def add(i, delta):
        while i <= m:
            tree[i] += delta
            i += i & -i

    def kth(target):
        """Smallest rank whose prefix count reaches target (Fenwick binary lifting)."""
        pos = 0
        step = top
        while step:
            nxt = pos + step
            if nxt <= m and tree[nxt] < target:
                pos = nxt
                target -= tree[nxt]
            step >>= 1
        return pos + 1

    middle = (k + 1) // 2  # the lower median is the ceil(k/2)-th smallest
    out = []
    for i in range(n):
        add(r[i], 1)
        if i >= k:
            add(r[i - k], -1)
        if i >= k - 1:
            out.append(values[kth(middle) - 1])
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
```
