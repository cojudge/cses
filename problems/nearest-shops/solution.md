## Approach

For a city without a shop, the answer is the distance to its nearest shop, which a multi-source BFS from all shops computes. A city with a shop must ignore its own shop and needs the nearest shop with a different origin. So run the BFS on pairs (city, origin shop) and allow every city to be reached by at most two distinct origins. BFS processes pairs in non-decreasing distance, so the first two distinct origins that reach a city are its two nearest shops. A city with a shop takes the one that is not itself; other cities take the first. Each city is expanded at most twice, so the search stays linear. Cities with no other shop in their component get `-1`.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    shops = [int(x) for x in data[3:3 + k]]
    adj = [[] for _ in range(n + 1)]
    base = 3 + k
    for i in range(m):
        a, b = int(data[base + 2 * i]), int(data[base + 2 * i + 1])
        adj[a].append(b)
        adj[b].append(a)

    # For every city keep the two nearest shops with DIFFERENT origins: (distance, shop).
    nearest = [[] for _ in range(n + 1)]
    queue = deque()
    for s in shops:
        nearest[s].append((0, s))
        queue.append((s, s, 0))
    while queue:
        city, origin, dist = queue.popleft()
        for nxt in adj[city]:
            found = nearest[nxt]
            # BFS reaches cities in non-decreasing distance, so the first two distinct origins are the best two.
            if len(found) < 2 and all(o != origin for _, o in found):
                found.append((dist + 1, origin))
                queue.append((nxt, origin, dist + 1))

    out = []
    for v in range(1, n + 1):
        others = [d for d, o in nearest[v] if o != v]  # a shop in the city itself does not count
        out.append(others[0] if others else -1)
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
```
