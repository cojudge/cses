## Approach

A round trip is a simple cycle, which must have length at least 3 because the graph has no loops or parallel roads. Run a DFS from every unvisited city. In an undirected DFS every non-tree edge goes from a vertex to one of its ancestors, so the first time we see an already visited neighbour `u` that is not the parent of `v`, the tree path from `u` down to `v` plus the road `v–u` is a cycle. Collect it by following parents from `v` up to `u`. Use an explicit stack, because a path of 10^5 cities is too deep for recursion. If no such edge exists the graph is a forest and the answer is `IMPOSSIBLE`.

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
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        adj[b].append(a)

    parent = [0] * (n + 1)
    visited = [False] * (n + 1)
    next_edge = [0] * (n + 1)  # how many neighbours of v the DFS has looked at
    for root in range(1, n + 1):
        if visited[root]:
            continue
        visited[root] = True
        stack = [root]
        while stack:
            v = stack[-1]
            if next_edge[v] == len(adj[v]):
                stack.pop()
                continue
            u = adj[v][next_edge[v]]
            next_edge[v] += 1
            if u == parent[v]:
                continue
            if visited[u]:
                # u is an ancestor of v: the tree path u -> ... -> v plus edge v-u is a cycle.
                cycle = [u]
                x = v
                while x != u:
                    cycle.append(x)
                    x = parent[x]
                cycle.append(u)
                sys.stdout.write(f'{len(cycle)}\n{" ".join(map(str, cycle))}\n')
                return
            visited[u] = True
            parent[u] = v
            stack.append(u)
    sys.stdout.write('IMPOSSIBLE\n')


main()
```
