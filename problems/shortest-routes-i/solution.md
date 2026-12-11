## Approach

All flight lengths are positive, so Dijkstra's algorithm applies: repeatedly take the unsettled city with the smallest tentative distance from a priority queue and relax its outgoing flights. Instead of a decrease-key operation, push a new entry whenever a distance improves and skip entries that are out of date when popped. Distances can reach about `10^5 · 10^9 = 10^14`, so 32-bit integers overflow.

## Complexity Analysis

- **Time Complexity:** O((n + m) log m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys
import heapq


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b, c = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
        adj[a].append((b, c))

    INF = float('inf')
    dist = [INF] * (n + 1)
    dist[1] = 0
    heap = [(0, 1)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue  # stale entry: v was already settled with a smaller distance
        for u, c in adj[v]:
            nd = d + c
            if nd < dist[u]:
                dist[u] = nd
                heapq.heappush(heap, (nd, u))
    sys.stdout.write(' '.join(map(str, dist[1:])) + '\n')


main()
```
