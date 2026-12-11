## Approach

All cities reach each other exactly when city 1 reaches every city and every city reaches city 1: then any `a` can go to `b` via city 1. Check the first condition with a DFS from city 1, and the second with a DFS from city 1 in the reversed graph. If city `v` is missed by the first search, the pair `1 v` is a witness; if it is missed by the second, `v 1` is. Checking only the forward direction is a common mistake.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```python
import sys


def reachable_from_1(adj, n):
    seen = [False] * (n + 1)
    seen[1] = True
    stack = [1]
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if not seen[u]:
                seen[u] = True
                stack.append(u)
    return seen


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    forward = [[] for _ in range(n + 1)]
    backward = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        forward[a].append(b)
        backward[b].append(a)

    from_one = reachable_from_1(forward, n)   # cities city 1 can reach
    to_one = reachable_from_1(backward, n)    # cities that can reach city 1
    for v in range(2, n + 1):
        if not from_one[v]:
            sys.stdout.write(f'NO\n1 {v}\n')
            return
        if not to_one[v]:
            sys.stdout.write(f'NO\n{v} 1\n')
            return
    sys.stdout.write('YES\n')


main()
```
