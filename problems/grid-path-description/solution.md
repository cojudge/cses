## Approach

Backtrack over the path, moving only in directions the description allows, and prune hard. (1) If the path reaches the bottom-left corner before step 48, stop. (2) If the square straight ahead is blocked (wall or visited) while the squares to both sides are free, the unvisited squares are split into two regions that cannot both be visited, so stop. (3) Look at the free neighbours of the current square (other than the corner): one with no free neighbour of its own can never be visited, so stop; one with exactly one free neighbour is a dead end unless we step into it right now, so that move is forced, and two such squares mean failure. A border of "visited" cells around the 7×7 grid removes all bounds checks. With these rules even the all-`?` description (88418 paths) takes only a couple of seconds in CPython.

## Complexity Analysis

- **Time Complexity:** Exponential, but heavily pruned
- **Space Complexity:** O(48) recursion depth

## Implementation

```python
import sys

def main():
    desc = sys.stdin.readline().strip()
    W = 9
    vis = [True] * (W * W)
    for r in range(1, 8):
        for c in range(1, 8):
            vis[r * W + c] = False
    step_of = {'U': -W, 'D': W, 'L': -1, 'R': 1}
    allowed = [frozenset(step_of.values()) if ch == '?' else frozenset([step_of[ch]]) for ch in desc]
    DIRS = (-W, W, -1, 1)
    target = 7 * W + 1
    count = 0

    def go(p, step):
        nonlocal count
        if p == target:
            if step == 48:
                count += 1
            return
        up, down, left, right = vis[p - W], vis[p + W], vis[p - 1], vis[p + 1]
        if up and down and not left and not right:
            return
        if left and right and not up and not down:
            return
        # A free neighbour (other than the target) with exactly one free
        # neighbour of its own must be entered next; two such cells, or one
        # with none, mean a dead end.
        forced = 0
        for d in DIRS:
            q = p + d
            if not vis[q] and q != target:
                free = (not vis[q - W]) + (not vis[q + W]) + (not vis[q - 1]) + (not vis[q + 1])
                if free == 0:
                    return
                if free == 1:
                    if forced:
                        return
                    forced = d
        options = (forced,) if forced else DIRS
        allow = allowed[step]
        for d in options:
            if d in allow:
                q = p + d
                if not vis[q]:
                    vis[q] = True
                    go(q, step + 1)
                    vis[q] = False

    vis[W + 1] = True
    go(W + 1, 0)
    print(count)

main()
```
