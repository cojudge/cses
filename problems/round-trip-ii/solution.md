## Approach

Run a depth-first search that keeps three states per city: unvisited, on the current DFS path, and finished. A flight `v → u` where `u` is still on the current path is a back edge: the path from `u` down to `v` followed by that flight is a directed cycle, so print that slice of the path plus `u` again. Flights into finished cities can never close a cycle through the current path (unlike in undirected graphs, a merely "visited" neighbour proves nothing). If the DFS completes without a back edge the graph is acyclic and the answer is `IMPOSSIBLE`. Keep the DFS iterative to survive paths of 10^5 cities.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys

NEW, ON_PATH, DONE = 0, 1, 2


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        adj[int(data[2 + 2 * i])].append(int(data[3 + 2 * i]))

    state = [NEW] * (n + 1)
    next_edge = [0] * (n + 1)
    for root in range(1, n + 1):
        if state[root] != NEW:
            continue
        path = [root]  # the current DFS path, in order
        state[root] = ON_PATH
        while path:
            v = path[-1]
            if next_edge[v] == len(adj[v]):
                state[v] = DONE
                path.pop()
                continue
            u = adj[v][next_edge[v]]
            next_edge[v] += 1
            if state[u] == ON_PATH:
                # u ... v is part of the current path, and the flight v -> u closes it.
                cycle = path[path.index(u):] + [u]
                sys.stdout.write(f'{len(cycle)}\n{" ".join(map(str, cycle))}\n')
                return
            if state[u] == NEW:
                state[u] = ON_PATH
                path.append(u)
    sys.stdout.write('IMPOSSIBLE\n')


main()
```
