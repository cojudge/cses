## Approach

This is maximum bipartite matching. Kuhn's algorithm processes the boys one by one and searches for an augmenting path: try each girl the boy likes; if she is free, pair them, otherwise try to re-pair her current partner with another girl, recursively. Girls visited in the current search are marked so each is tried once per search. If a path is found, every boy on it switches to the girl he was trying, increasing the matching by one; by Berge's theorem the matching is maximum when no augmenting path exists. A greedy matching without re-pairing can get stuck far below the optimum.

## Complexity Analysis

- **Time Complexity:** O(n·k)
- **Space Complexity:** O(n + m + k)

## Implementation

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    likes = [[] for _ in range(n + 1)]
    for i in range(k):
        likes[int(data[3 + 2 * i])].append(int(data[4 + 2 * i]))

    partner_of_girl = [0] * (m + 1)
    partner_of_boy = [0] * (n + 1)

    def augment(boy):
        """Kuhn's augmenting path search from `boy`, written with an explicit stack."""
        visited = [False] * (m + 1)
        # Each frame: (boy, index of the next girl to try). came_from[i] = girl tried by frame i.
        stack = [[boy, 0]]
        tried_girl = []
        while stack:
            frame = stack[-1]
            b, i = frame
            if i == len(likes[b]):
                stack.pop()
                if tried_girl:
                    tried_girl.pop()
                continue
            frame[1] += 1
            g = likes[b][i]
            if visited[g]:
                continue
            visited[g] = True
            tried_girl.append(g)
            if partner_of_girl[g] == 0:
                # Augment: every boy on the stack switches to the girl he was trying.
                for (bb, _), gg in zip(stack, tried_girl):
                    partner_of_girl[gg] = bb
                    partner_of_boy[bb] = gg
                return True
            stack.append([partner_of_girl[g], 0])  # try to move her current partner
        return False

    pairs = sum(augment(b) for b in range(1, n + 1))
    lines = [str(pairs)] + [f'{b} {partner_of_boy[b]}' for b in range(1, n + 1) if partner_of_boy[b]]
    sys.stdout.write('\n'.join(lines) + '\n')


main()
```
