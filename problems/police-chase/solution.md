## Approach

The minimum number of streets separating crossings 1 and `n` equals the maximum number of edge-disjoint routes between them (max-flow min-cut). Model every two-way street as a pair of opposite arcs of capacity 1 that serve as each other's reverse residual arc, and augment one unit at a time with BFS until no route remains; there are at most `deg(1) < n` augmentations. Afterwards, the crossings reachable from 1 in the residual graph form one side of a minimum cut, and the streets with exactly one endpoint on that side are the streets to close; their number equals the flow.

## Complexity Analysis

- **Time Complexity:** O(n·(n + m))
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    streets = [(int(data[2 + 2 * i]), int(data[3 + 2 * i])) for i in range(m)]
    # An undirected street = two residual arcs of capacity 1 that are each other's reverse.
    head = [[] for _ in range(n + 1)]
    to, cap = [], []
    for a, b in streets:
        head[a].append(len(to)); to.append(b); cap.append(1)
        head[b].append(len(to)); to.append(a); cap.append(1)

    def residual_bfs():
        via = [-1] * (n + 1)
        via[1] = -2
        queue = deque([1])
        while queue:
            v = queue.popleft()
            for e in head[v]:
                if cap[e] > 0 and via[to[e]] == -1:
                    via[to[e]] = e
                    queue.append(to[e])
        return via

    # Augment unit flow along shortest residual paths until none is left.
    flow = 0
    while True:
        via = residual_bfs()
        if via[n] == -1:
            break
        v = n
        while v != 1:
            e = via[v]
            cap[e] -= 1
            cap[e ^ 1] += 1
            v = to[e ^ 1]
        flow += 1

    # Crossings reachable in the final residual graph form the bank's side of a minimum cut.
    bank_side = [x != -1 for x in residual_bfs()]
    cut = [f'{a} {b}' for a, b in streets if bank_side[a] != bank_side[b]]
    sys.stdout.write(f'{flow}\n' + ''.join(line + '\n' for line in cut))


main()
```
