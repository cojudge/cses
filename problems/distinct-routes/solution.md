## Approach

The number of days is the maximum number of edge-disjoint routes from room 1 to room `n`, which equals the maximum flow when every teleporter has capacity 1. Compute it with unit augmenting paths (each BFS finds one more route, using reverse residual arcs to reroute earlier ones). Then decompose the flow: a teleporter carries flow when its residual capacity dropped to 0; starting from room 1, repeatedly leave the current room through an unused flow-carrying teleporter until room `n` is reached. Flow conservation guarantees such a teleporter always exists, and removing each one as it is used makes the routes edge-disjoint. A route may revisit a room; that is allowed.

## Complexity Analysis

- **Time Complexity:** O(n·m) augmentations bounded by deg(1), each O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    head = [[] for _ in range(n + 1)]
    to, cap = [], []
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        head[a].append(len(to)); to.append(b); cap.append(1)   # teleporter (even id)
        head[b].append(len(to)); to.append(a); cap.append(0)   # residual reverse arc

    # Unit-capacity augmenting paths (Edmonds-Karp).
    days = 0
    while True:
        via = [-1] * (n + 1)
        via[1] = -2
        queue = deque([1])
        while queue and via[n] == -1:
            v = queue.popleft()
            for e in head[v]:
                if cap[e] > 0 and via[to[e]] == -1:
                    via[to[e]] = e
                    queue.append(to[e])
        if via[n] == -1:
            break
        v = n
        while v != 1:
            e = via[v]
            cap[e] -= 1
            cap[e ^ 1] += 1
            v = to[e ^ 1]
        days += 1

    # Decompose: a teleporter carries flow when its capacity dropped to 0.
    flow_out = [[e for e in head[v] if e % 2 == 0 and cap[e] == 0] for v in range(n + 1)]
    out = [str(days)]
    for _ in range(days):
        route = [1]
        while route[-1] != n:
            e = flow_out[route[-1]].pop()  # each flow teleporter is used by exactly one route
            route.append(to[e])
        out.append(str(len(route)))
        out.append(' '.join(map(str, route)))
    sys.stdout.write('\n'.join(out) + '\n')


main()
```
