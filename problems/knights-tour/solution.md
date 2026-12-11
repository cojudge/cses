## Approach

Plain backtracking over knight moves is hopeless in the worst case, but Warnsdorff's heuristic makes it fast: from the current square, try the next squares in increasing order of how many unvisited squares they can still reach. Squares that are hard to reach (corners, edges) are thereby visited early, before they become isolated. On an 8×8 board this greedy order succeeds from every start with little or no backtracking, and wrapping it in a depth-first search with an explicit stack guarantees a full tour even when a tie is broken badly. Note the input gives the column first and the row second.

## Complexity Analysis

- **Time Complexity:** O(64 · 8^2) in practice (exponential worst case for backtracking, never reached here)
- **Space Complexity:** O(64)

## Implementation

```python
import sys

MOVES = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def main():
    x, y = map(int, sys.stdin.buffer.read().split())
    board = [[0] * 8 for _ in range(8)]

    def free(r, c):
        return 0 <= r < 8 and 0 <= c < 8 and board[r][c] == 0

    def onward(r, c):
        return sum(free(r + dr, c + dc) for dr, dc in MOVES)

    def ordered_moves(r, c):
        # Warnsdorff: try the squares with the fewest onward moves first.
        squares = [(r + dr, c + dc) for dr, dc in MOVES if free(r + dr, c + dc)]
        return sorted(squares, key=lambda s: onward(*s))

    # Depth-first search with an explicit stack of candidate iterators (backtracking).
    r, c = y - 1, x - 1
    board[r][c] = 1
    path = [(r, c)]
    options = [iter(ordered_moves(r, c))]
    while len(path) < 64:
        nxt = next(options[-1], None)
        if nxt is None:            # dead end: undo the last square
            pr, pc = path.pop()
            board[pr][pc] = 0
            options.pop()
            continue
        r, c = nxt
        path.append(nxt)
        board[r][c] = len(path)
        options.append(iter(ordered_moves(r, c)))

    sys.stdout.write('\n'.join(' '.join(map(str, row)) for row in board) + '\n')


main()
```
