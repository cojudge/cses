## Approach

Within a strongly connected component every room can be visited and you can leave through any of its rooms, so you either collect all of a component's coins or none. Contract each component (found with Kosaraju or Tarjan) into one node whose value is the sum of its coins. The contracted graph is acyclic, so the best walk is a maximum-weight path, computed by dynamic programming in topological order: `best[c] = value[c] + max(best[p])` over components `p` with an edge into `c`. The answer is the largest `best[c]`; it can reach about 10^14, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    coins = [0] + [int(x) for x in data[2:2 + n]]
    graph = [[] for _ in range(n + 1)]
    reverse = [[] for _ in range(n + 1)]
    base = 2 + n
    for i in range(m):
        a, b = int(data[base + 2 * i]), int(data[base + 2 * i + 1])
        graph[a].append(b)
        reverse[b].append(a)

    # Kosaraju pass 1: rooms by finishing time.
    seen = [False] * (n + 1)
    order = []
    for root in range(1, n + 1):
        if seen[root]:
            continue
        seen[root] = True
        stack = [(root, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(graph[v]):
                stack.append((v, i + 1))
                u = graph[v][i]
                if not seen[u]:
                    seen[u] = True
                    stack.append((u, 0))
            else:
                order.append(v)

    # Pass 2: components in topological order (component 0 has no incoming edges from others).
    comp = [-1] * (n + 1)
    value = []  # total coins per component
    for root in reversed(order):
        if comp[root] >= 0:
            continue
        cid = len(value)
        comp[root] = cid
        total = 0
        stack = [root]
        while stack:
            v = stack.pop()
            total += coins[v]
            for u in reverse[v]:
                if comp[u] < 0:
                    comp[u] = cid
                    stack.append(u)
        value.append(total)

    # DP on the condensation: best[c] = most coins on a walk that ends in component c.
    # Edges go from smaller to larger component ids, so increasing id order is topological.
    k = len(value)
    incoming_best = [0] * k
    edges_out = [[] for _ in range(k)]
    for a in range(1, n + 1):
        for b in graph[a]:
            if comp[a] != comp[b]:
                edges_out[comp[a]].append(comp[b])
    answer = 0
    for c in range(k):
        best = incoming_best[c] + value[c]
        answer = max(answer, best)
        for d in edges_out[c]:
            if best > incoming_best[d]:
                incoming_best[d] = best
    sys.stdout.write(f'{answer}\n')


main()
```
