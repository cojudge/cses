## Approach

Breadth-first search from `A` reaches cells in increasing distance, so the first time `B` is dequeued or discovered its distance is the shortest. For every cell, remember the move (`U`, `D`, `L`, `R`) that first reached it; after the search, start at `B` and repeatedly undo the stored move until you are back at `A`, then reverse the collected letters. Rebuilding by stored moves avoids keeping whole paths in the queue.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n·m)

## Implementation

```python
import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    cells = b''.join(data[2:2 + n])
    start, end = cells.index(b'A'), cells.index(b'B')
    total = n * m

    # came_from[c] = letter of the move that first reached c (0 = not reached yet)
    came_from = bytearray(total)
    came_from[start] = ord('S')
    queue = deque([start])
    wall = ord('#')
    while queue and not came_from[end]:
        cell = queue.popleft()
        row, col = divmod(cell, m)
        for ok, nxt, letter in ((row > 0, cell - m, 'U'), (row < n - 1, cell + m, 'D'),
                                (col > 0, cell - 1, 'L'), (col < m - 1, cell + 1, 'R')):
            if ok and not came_from[nxt] and cells[nxt] != wall:
                came_from[nxt] = ord(letter)
                queue.append(nxt)

    if not came_from[end]:
        sys.stdout.write('NO\n')
        return

    # Walk back from B, undoing each move.
    undo = {ord('U'): m, ord('D'): -m, ord('L'): 1, ord('R'): -1}
    path = []
    cell = end
    while cell != start:
        move = came_from[cell]
        path.append(chr(move))
        cell += undo[move]
    path.reverse()
    sys.stdout.write(f'YES\n{len(path)}\n{"".join(path)}\n')


main()
```
