## Approach

A valid split is a 2-colouring of the friendship graph, which exists exactly when the graph is bipartite (has no odd cycle). Process each connected component separately: give its first pupil team 1, then traverse the component (DFS or BFS) and give every newly reached friend the opposite team of the pupil who reached them. If an edge ever joins two pupils already in the same team, the component contains an odd cycle and the answer is `IMPOSSIBLE`. Do not forget isolated pupils and components not containing pupil 1.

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

    team = [0] * (n + 1)  # 0 = not assigned yet
    for start in range(1, n + 1):
        if team[start]:
            continue
        team[start] = 1
        stack = [start]
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if team[u] == 0:
                    team[u] = 3 - team[v]  # the other team
                    stack.append(u)
                elif team[u] == team[v]:
                    sys.stdout.write('IMPOSSIBLE\n')
                    return
    sys.stdout.write(' '.join(map(str, team[1:])) + '\n')


main()
```
