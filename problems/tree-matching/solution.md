## Approach

Root the tree at node 1 and process nodes bottom-up. When a node is still unmatched, match it with one of its still-unmatched children if such a child exists. Pairing a leaf with its parent is always safe — that edge can be added without blocking a better use of either endpoint — and processing children before parents lets this greedy choice propagate correctly up the tree.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    adj = [[] for _ in range(n + 1)]
    for i in range(1, 1 + 2 * (n - 1), 2):
        a, b = data[i], data[i + 1]
        adj[a].append(b)
        adj[b].append(a)

    # Root the tree at node 1 with an iterative stack (parents before children).
    parent = [0] * (n + 1)
    parent[1] = -1
    order = []
    stack = [1]
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                stack.append(v)

    # Bottom-up greedy: work from the leaves towards the root. Whenever a
    # node is still unmatched, match it with one still-unmatched child.
    # Pairing a leaf with its parent is always safe, so this greedy is optimal.
    matched = [False] * (n + 1)
    matching = 0
    for u in reversed(order):
        if matched[u]:
            continue
        for v in adj[u]:
            if v != parent[u] and not matched[v]:
                matched[u] = matched[v] = True
                matching += 1
                break

    sys.stdout.write(str(matching) + '\n')


main()
```
