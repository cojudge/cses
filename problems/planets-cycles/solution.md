## Approach

Starting from a planet you visit distinct planets until the first repeat, so the number of teleports equals the number of distinct planets reached: the length of the tail leading to a cycle plus the length of that cycle. Planets on a cycle have the cycle length as answer, and any other planet has its successor's answer plus one. Walk from each unprocessed planet, recording the walk, until you reach a planet whose answer is known or one already on the current walk (a new cycle). Assign the cycle length to the cycle part, then fill the tail backwards. Each planet is walked over once, and no recursion is needed.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    nxt = [0] + [int(x) for x in data[1:n + 1]]

    answer = [0] * (n + 1)      # 0 = not computed yet
    position = [-1] * (n + 1)   # index on the walk currently being built
    for start in range(1, n + 1):
        if answer[start]:
            continue
        walk = []
        v = start
        while answer[v] == 0 and position[v] == -1:
            position[v] = len(walk)
            walk.append(v)
            v = nxt[v]
        if answer[v] == 0:
            # We came back to a planet of this very walk: walk[position[v]:] is a new cycle.
            cycle_start = position[v]
            cycle_length = len(walk) - cycle_start
            for u in walk[cycle_start:]:
                answer[u] = cycle_length
            walk = walk[:cycle_start]
        # The remaining planets form a tail; each one makes one more teleport than its successor.
        for u in reversed(walk):
            answer[u] = answer[nxt[u]] + 1
    sys.stdout.write(' '.join(map(str, answer[1:])) + '\n')


main()
```
