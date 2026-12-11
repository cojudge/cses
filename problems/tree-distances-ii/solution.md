## Approach

Root the tree at node 1. A bottom-up pass computes subtree sizes and, for the root, the sum of distances to all nodes: each child contributes its own internal distance sum plus one extra step for every node in the child's subtree. Then reroot top-down: moving the viewpoint across an edge to a child makes nodes in the child's subtree one step closer and all other nodes one step farther, a change of `n - 2 * size[child]`. Answers can reach about 2·10^10, so 64-bit integers are needed in fixed-width languages.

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

    # Root the tree at node 1 with an iterative stack (no recursion: a
    # chain of 200000 nodes would overflow a recursive DFS).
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

    children = [[] for _ in range(n + 1)]
    for u in range(2, n + 1):
        children[parent[u]].append(u)

    # Bottom-up: subtree sizes, and down_sum[u] = sum of distances from u
    # to the nodes inside u's subtree.
    size = [1] * (n + 1)
    down_sum = [0] * (n + 1)
    for u in reversed(order):
        for c in children[u]:
            size[u] += size[c]
            down_sum[u] += down_sum[c] + size[c]

    # Reroot top-down. Moving the viewpoint from a node to its child makes
    # every node in the child's subtree one step closer (-size[child]) and
    # every other node one step farther (+(n - size[child])).
    ans = down_sum[:]
    for u in order:
        for c in children[u]:
            ans[c] = ans[u] + (n - 2 * size[c])

    sys.stdout.write(' '.join(str(ans[i]) for i in range(1, n + 1)) + '\n')


main()
```
