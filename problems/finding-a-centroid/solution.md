## Approach

Root the tree at node 1 (iteratively, so a chain-shaped tree is safe) and compute subtree sizes in a bottom-up pass. From any node, the size of the side lying towards a neighbour is either that neighbour's subtree size, or `n` minus the node's own subtree size when the neighbour is its parent. Starting at the root, repeatedly move to a neighbour whose side contains more than `n / 2` nodes: the side sizes strictly shrink along the walk, so it terminates at a node where every side has at most `n / 2` nodes — a centroid. Such a walk can never loop because the heavy side always loses at least the nodes left behind.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]

    adj = [[] for _ in range(n + 1)]
    pos = 1
    for _ in range(n - 1):
        a, b = data[pos], data[pos + 1]
        pos += 2
        adj[a].append(b)
        adj[b].append(a)

    # Root the tree at 1 with an iterative walk (a chain-shaped tree is
    # far too deep for recursion) and compute subtree sizes bottom-up.
    parent = [0] * (n + 1)
    parent[1] = -1
    order = [1]
    for u in order:
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)

    size = [1] * (n + 1)
    for u in reversed(order):
        if parent[u] > 0:
            size[parent[u]] += size[u]

    # Walk from the root towards any neighbour whose side holds more than
    # n // 2 nodes. The walk must stop: the side shrinks at every step,
    # and the stopping node has no side larger than n // 2, i.e. it is a
    # centroid.
    limit = n // 2
    cur = 1
    moved = True
    while moved:
        moved = False
        for v in adj[cur]:
            side = n - size[cur] if v == parent[cur] else size[v]
            if side > limit:
                cur = v
                moved = True
                break

    sys.stdout.write(str(cur) + '\n')


main()
```
