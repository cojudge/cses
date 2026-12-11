## Approach

Each new road can merge at most two connected components, so with `c` components at least `c − 1` roads are needed, and `c − 1` suffice: pick one city from every component and connect them in a chain. Find the components with an iterative DFS/BFS (or union-find) and output the chain.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        adj[b].append(a)

    # One representative city per connected component.
    seen = [False] * (n + 1)
    leaders = []
    for start in range(1, n + 1):
        if seen[start]:
            continue
        leaders.append(start)
        seen[start] = True
        stack = [start]
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if not seen[u]:
                    seen[u] = True
                    stack.append(u)

    # Chain the components: leader[i-1] -- leader[i].
    lines = [str(len(leaders) - 1)]
    for i in range(1, len(leaders)):
        lines.append(f'{leaders[i - 1]} {leaders[i]}')
    sys.stdout.write('\n'.join(lines) + '\n')


main()
```
