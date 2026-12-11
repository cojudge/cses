## Approach

All connections cost the same, so a breadth-first search from computer `1` visits computers in order of their distance and gives shortest routes. Record for every computer the one that discovered it; if `n` was reached, follow these parents from `n` back to `1` and reverse the list. The answer `k` is the number of computers on that route, which is the distance plus one.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        adj[b].append(a)

    # BFS from computer 1; parent[v] = computer that discovered v.
    parent = [0] * (n + 1)
    parent[1] = -1
    queue = deque([1])
    while queue:
        v = queue.popleft()
        for u in adj[v]:
            if parent[u] == 0:
                parent[u] = v
                queue.append(u)

    if parent[n] == 0:
        sys.stdout.write('IMPOSSIBLE\n')
        return
    route = []
    v = n
    while v != -1:
        route.append(v)
        v = parent[v]
    route.reverse()
    sys.stdout.write(f'{len(route)}\n{" ".join(map(str, route))}\n')


main()
```
