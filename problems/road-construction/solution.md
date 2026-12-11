## Approach

Maintain the components with a union-find structure that stores each component's size at its root. Initially there are `n` components of size 1. For each new road, find the roots of its endpoints; if they differ, merge the smaller tree into the larger, add the sizes, decrease the component count and update the largest size (it can only grow). A road inside one component changes nothing, which a naive solution that always adds sizes gets wrong.

## Complexity Analysis

- **Time Complexity:** O((n + m) α(n))
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    components, largest = n, 1
    out = []
    for i in range(m):
        a, b = find(int(data[2 + 2 * i])), find(int(data[3 + 2 * i]))
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a          # attach the smaller component below the larger
            size[a] += size[b]
            components -= 1
            largest = max(largest, size[a])
        out.append(f'{components} {largest}')
    sys.stdout.write('\n'.join(out) + '\n')


main()
```
