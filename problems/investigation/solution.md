## Approach

Run Dijkstra from city 1 and carry three extra values per city: the number of cheapest routes, and the minimum and maximum number of flights among them. When a city is settled its values are final, because all prices are positive and every predecessor on a cheapest route is settled earlier. Relaxing a flight `v → u` with a strictly smaller price overwrites `u`'s values with `v`'s (counts copied, flight numbers plus one); an equal price merges them (counts added modulo `10^9+7`, min/max combined). Stale queue entries are skipped so each city is expanded once.

## Complexity Analysis

- **Time Complexity:** O((n + m) log m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys
import heapq

MOD = 10**9 + 7


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b, c = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
        adj[a].append((b, c))

    INF = float('inf')
    dist = [INF] * (n + 1)
    count = [0] * (n + 1)        # number of cheapest routes (mod MOD)
    fewest = [0] * (n + 1)       # min flights over cheapest routes
    most = [0] * (n + 1)         # max flights over cheapest routes
    dist[1], count[1] = 0, 1
    heap = [(0, 1)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        # v is settled: its four values are final, so extend them along every flight.
        for u, c in adj[v]:
            nd = d + c
            if nd < dist[u]:          # strictly cheaper: start over
                dist[u] = nd
                count[u] = count[v]
                fewest[u] = fewest[v] + 1
                most[u] = most[v] + 1
                heapq.heappush(heap, (nd, u))
            elif nd == dist[u]:       # equally cheap: merge
                count[u] = (count[u] + count[v]) % MOD
                fewest[u] = min(fewest[u], fewest[v] + 1)
                most[u] = max(most[u], most[v] + 1)
    sys.stdout.write(f'{dist[n]} {count[n]} {fewest[n]} {most[n]}\n')


main()
```
