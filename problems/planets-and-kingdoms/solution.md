## Approach

Kingdoms are the strongly connected components of the teleporter graph. Kosaraju's algorithm finds them in two passes: a DFS over the whole graph records planets in order of finishing time; then, taking planets in decreasing finishing time, a search in the reversed graph from each still unlabelled planet labels exactly one component. The planet that finishes last lies in a source component, which in the reversed graph is a sink, so the search cannot leak into other kingdoms. Both passes are written iteratively to handle components of 10^5 planets.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    forward = [[] for _ in range(n + 1)]
    backward = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        forward[a].append(b)
        backward[b].append(a)

    # Pass 1: iterative DFS on the graph, recording planets by finishing time.
    visited = [False] * (n + 1)
    finished = []
    for root in range(1, n + 1):
        if visited[root]:
            continue
        visited[root] = True
        stack = [(root, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(forward[v]):
                stack.append((v, i + 1))
                u = forward[v][i]
                if not visited[u]:
                    visited[u] = True
                    stack.append((u, 0))
            else:
                finished.append(v)

    # Pass 2: on the reversed graph, in decreasing finishing time; each search is one kingdom.
    kingdom = [0] * (n + 1)
    count = 0
    for root in reversed(finished):
        if kingdom[root]:
            continue
        count += 1
        kingdom[root] = count
        stack = [root]
        while stack:
            v = stack.pop()
            for u in backward[v]:
                if not kingdom[u]:
                    kingdom[u] = count
                    stack.append(u)
    sys.stdout.write(f'{count}\n{" ".join(map(str, kingdom[1:]))}\n')


main()
```
