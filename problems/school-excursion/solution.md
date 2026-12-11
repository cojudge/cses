## Approach

Each wish forces its two children to pick the same attraction, so all children in one connected component of the wish graph must visit the same attraction. The groups are therefore exactly the connected components, and the number visiting Korkeasaari in any valid assignment is a sum of sizes of a subfamily of these components. Computing the subset sums of the component sizes with a bitset (shifting and OR-ing the bitset by each component size) marks precisely the achievable totals, which are output as a bit string.

## Complexity Analysis

- **Time Complexity:** O(n alpha(n) + m alpha(n)) for union-find plus O(n^2 / wordsize) bitset shifts in the worst case
- **Space Complexity:** O(n)

## Implementation

```python
import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n, m = int(data[0]), int(data[1])
    edges = []
    idx = 2
    for _ in range(m):
        edges.append((int(data[idx]), int(data[idx + 1])))
        idx += 2

    # Connected components of the wish graph (union-find): every
    # component must choose one attraction together.
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

    comp_sizes = Counter(find(i) for i in range(1, n + 1)).values()

    # Subset sums of the component sizes as a bitset in a Python int:
    # bit s is set iff some subfamily of components has total size s.
    bits = 1
    for s in comp_sizes:
        bits |= bits << s

    answer = ''.join('1' if (bits >> i) & 1 else '0' for i in range(1, n + 1))
    sys.stdout.write(answer + "\n")


main()
```
