## Approach

Let `ways[v]` be the number of routes from level 1 to level `v`. In a DAG, `ways[v]` is the sum of `ways[u]` over all teleporters `u → v`, and it is final once all its predecessors are final, so process the levels in topological order (Kahn's algorithm) and push each level's count to its successors. Start with `ways[1] = 1`; levels unreachable from 1 simply keep 0. Parallel teleporters count as different ways, and every addition is taken modulo `10^9+7`.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys

MOD = 10**9 + 7


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        indegree[b] += 1

    # Kahn's algorithm gives a topological order; push counts forward along it.
    ways = [0] * (n + 1)
    ways[1] = 1
    queue = [v for v in range(1, n + 1) if indegree[v] == 0]
    for v in queue:  # the list grows while we iterate over it
        for u in adj[v]:
            ways[u] = (ways[u] + ways[v]) % MOD
            indegree[u] -= 1
            if indegree[u] == 0:
                queue.append(u)
    sys.stdout.write(f'{ways[n]}\n')


main()
```
