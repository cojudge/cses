## Approach

We need a directed Euler path from level 1 to level `n`. It requires `out(1) − in(1) = 1`, `in(n) − out(n) = 1` and equal in- and out-degree for every other level; checking degrees is not enough, because some teleporters might not be reachable from level 1. Run Hierholzer's algorithm from level 1: follow unused teleporters with an explicit stack, and when a level has no unused teleporters left, pop it into the route. The route comes out reversed. If it contains all `m + 1` visits, print it reversed; otherwise some teleporters were never reached and the answer is `IMPOSSIBLE`.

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
    indegree = [0] * (n + 1)
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        indegree[b] += 1

    # Degree conditions for an Euler path that starts at 1 and ends at n.
    for v in range(1, n + 1):
        balance = len(adj[v]) - indegree[v]
        expected = 1 if v == 1 else (-1 if v == n else 0)
        if balance != expected:
            sys.stdout.write('IMPOSSIBLE\n')
            return

    # Hierholzer: each adjacency list is consumed from the back, so every teleporter is used once.
    stack = [1]
    route = []
    while stack:
        v = stack[-1]
        if adj[v]:
            stack.append(adj[v].pop())
        else:
            route.append(stack.pop())

    if len(route) != m + 1:  # some teleporters are not reachable from level 1
        sys.stdout.write('IMPOSSIBLE\n')
        return
    route.reverse()
    sys.stdout.write(' '.join(map(str, route)) + '\n')


main()
```
