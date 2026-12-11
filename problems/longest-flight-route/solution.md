## Approach

In a DAG the longest route can be computed by dynamic programming in topological order: `cities[v]` is the maximum number of cities on a route from city 1 to `v`, with `cities[1] = 1` and `cities[u] = max(cities[v] + 1)` over flights `v → u`. Processing cities in topological order guarantees `cities[v]` is final before it is extended. Only cities reachable from city 1 (non-zero value) may be extended; otherwise a longer path that starts elsewhere would leak in. Remember the predecessor that gave each maximum and follow it back from `n` to print the route.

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
        adj[int(data[2 + 2 * i])].append(int(data[3 + 2 * i]))

    # Topological order with an iterative DFS (reverse postorder).
    state = [0] * (n + 1)
    postorder = []
    for root in range(1, n + 1):
        if state[root]:
            continue
        state[root] = 1
        stack = [(root, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(adj[v]):
                stack.append((v, i + 1))
                u = adj[v][i]
                if not state[u]:
                    state[u] = 1
                    stack.append((u, 0))
            else:
                postorder.append(v)
    order = postorder[::-1]

    # cities[v] = most cities on a route 1 -> v (0 if v is unreachable from 1).
    cities = [0] * (n + 1)
    prev = [0] * (n + 1)
    cities[1] = 1
    for v in order:
        if cities[v] == 0:
            continue
        for u in adj[v]:
            if cities[v] + 1 > cities[u]:
                cities[u] = cities[v] + 1
                prev[u] = v

    if cities[n] == 0:
        sys.stdout.write('IMPOSSIBLE\n')
        return
    route = [n]
    while route[-1] != 1:
        route.append(prev[route[-1]])
    route.reverse()
    sys.stdout.write(f'{len(route)}\n{" ".join(map(str, route))}\n')


main()
```
