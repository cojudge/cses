## Approach

The requirements form a directed graph and we need a topological order. Kahn's algorithm counts the unfinished prerequisites of every course, starts with all courses that have none, and each time a course is taken decrements the counters of the courses that depend on it, enqueueing those that reach zero. The order in which courses leave the queue is valid. If fewer than `n` courses are ever taken, the remaining ones lie on or depend on a cycle, so the answer is `IMPOSSIBLE`. A requirement `a → a` is a cycle by itself.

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
    missing = [0] * (n + 1)  # number of unfinished prerequisites
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        missing[b] += 1

    order = [v for v in range(1, n + 1) if missing[v] == 0]
    i = 0
    while i < len(order):  # `order` doubles as the queue
        v = order[i]
        i += 1
        for u in adj[v]:
            missing[u] -= 1
            if missing[u] == 0:
                order.append(u)

    if len(order) < n:
        sys.stdout.write('IMPOSSIBLE\n')  # the leftover courses lie on or behind a cycle
    else:
        sys.stdout.write(' '.join(map(str, order)) + '\n')


main()
```
