## Approach

The answer is the maximum flow from computer 1 to computer `n`. Edmonds–Karp repeatedly finds a shortest augmenting path in the residual graph with BFS, pushes its bottleneck capacity, and adds the same amount to the reverse residual edges so later paths can undo earlier choices; without those reverse edges a greedy choice can block the optimum. Using shortest paths bounds the number of augmentations by O(n·m), which is tiny here. Capacities sum to well over 2^31, so use 64-bit integers (Python ints are fine).

## Complexity Analysis

- **Time Complexity:** O(n·m^2) for Edmonds–Karp (far less in practice)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    # Residual graph as an edge list: edge e and its reverse e ^ 1.
    head = [[] for _ in range(n + 1)]
    to, cap = [], []
    for i in range(m):
        a, b, c = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
        head[a].append(len(to)); to.append(b); cap.append(c)
        head[b].append(len(to)); to.append(a); cap.append(0)

    source, sink = 1, n
    flow = 0
    # Edmonds-Karp: augment along a shortest path in the residual graph.
    while source != sink:
        via = [-1] * (n + 1)  # residual edge used to reach each computer
        via[source] = -2
        queue = deque([source])
        while queue and via[sink] == -1:
            v = queue.popleft()
            for e in head[v]:
                if cap[e] > 0 and via[to[e]] == -1:
                    via[to[e]] = e
                    queue.append(to[e])
        if via[sink] == -1:
            break
        # bottleneck along the path, then push it
        push = float('inf')
        v = sink
        while v != source:
            e = via[v]
            push = min(push, cap[e])
            v = to[e ^ 1]
        v = sink
        while v != source:
            e = via[v]
            cap[e] -= push
            cap[e ^ 1] += push
            v = to[e ^ 1]
        flow += push
    sys.stdout.write(f'{flow}\n')


main()
```
