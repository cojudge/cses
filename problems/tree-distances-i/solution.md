## Approach

Root the tree at node 1 and first compute downward heights: `down[u]` is the longest path from `u` into its subtree. Then reroot top-down keeping `up[u]`, the longest path from `u` that leaves its subtree. For a child, that outside path goes through the parent and must avoid the child's own branch, so it uses the better of the parent's `up` value and the best sibling branch — which is why the two largest child heights at each node are tracked. The answer for a node is the larger of its downward height and its `up` value.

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

    # down[u]: longest path from u downwards into its own subtree.
    down = [0] * (n + 1)
    for u in reversed(order):
        for c in children[u]:
            down[u] = max(down[u], down[c] + 1)

    # Reroot top-down. up[u] is the longest path from u that leaves u's
    # subtree (0 for the root: only u itself). For a child, the best path
    # avoiding the child's branch is the better of the parent's own "up"
    # path and the best sibling branch.
    up = [0] * (n + 1)
    ans = [0] * (n + 1)
    for u in order:
        top1 = top2 = 0
        for c in children[u]:
            cand = down[c] + 1
            if cand > top1:
                top2 = top1
                top1 = cand
            elif cand > top2:
                top2 = cand
        ans[u] = max(top1, up[u])
        for c in children[u]:
            sibling = top2 if down[c] + 1 == top1 else top1
            up[c] = 1 + max(up[u], sibling, 0)
            ans[c] = max(down[c], up[c])

    sys.stdout.write(' '.join(str(ans[i]) for i in range(1, n + 1)) + '\n')


main()
```
