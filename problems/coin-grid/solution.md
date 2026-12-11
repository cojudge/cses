## Approach

Build a bipartite graph with the rows on one side and the columns on the other, joining row `i` to column `j` whenever that cell holds a coin. Choosing a row or column to clear picks a vertex of this graph, and every coin (edge) must have a chosen endpoint, so the task is a minimum vertex cover. By König's theorem its size equals a maximum matching, which a standard augmenting-path search finds; the cover itself is then read off from the vertices reachable by alternating paths starting at free rows — take the rows outside the reachable set and the columns inside it.

## Complexity Analysis

- **Time Complexity:** O(n·E) = O(n³) for the matching search on an n×n grid, plus a linear alternating reachability sweep
- **Space Complexity:** O(n²) for the grid and adjacency lists

## Implementation

```python
import sys
from collections import deque


def main():
    tokens = sys.stdin.buffer.read().decode().split()
    if not tokens:
        return
    n = int(tokens[0])
    rows = tokens[1:1 + n]

    # Bipartite graph: left side = rows, right side = columns, and an
    # edge joins row i with column j exactly when that cell has a coin.
    # Choosing a row or a column to clear is choosing a vertex cover,
    # so a minimum set of moves is a minimum vertex cover.
    adjacency = [
        [j for j, ch in enumerate(rows[i]) if ch == 'o']
        for i in range(n)
    ]

    match_col = [-1] * n

    def try_kuhn(u, seen):
        for v in adjacency[u]:
            if seen[v]:
                continue
            seen[v] = True
            if match_col[v] == -1 or try_kuhn(match_col[v], seen):
                match_col[v] = u
                return True
        return False

    for u in range(n):
        try_kuhn(u, [False] * n)

    match_row = [-1] * n
    for v, u in enumerate(match_col):
        if u != -1:
            match_row[u] = v

    # König's construction: vertices reachable from free rows by
    # alternating paths (unmatched edges row -> column, matched edges
    # column -> row). The cover is the rows outside this set together
    # with the columns inside it.
    vis_row = [False] * n
    vis_col = [False] * n
    row_queue = deque()
    col_queue = deque()
    for u in range(n):
        if match_row[u] == -1:
            vis_row[u] = True
            row_queue.append(u)

    while row_queue or col_queue:
        while row_queue:
            u = row_queue.popleft()
            for v in adjacency[u]:
                if match_col[v] == u:
                    continue
                if not vis_col[v]:
                    vis_col[v] = True
                    col_queue.append(v)
        while col_queue:
            v = col_queue.popleft()
            u = match_col[v]
            if u != -1 and not vis_row[u]:
                vis_row[u] = True
                row_queue.append(u)

    moves = []
    for i in range(n):
        if not vis_row[i]:
            moves.append(f"1 {i + 1}")
    for j in range(n):
        if vis_col[j]:
            moves.append(f"2 {j + 1}")

    sys.stdout.write(str(len(moves)) + "\n" + "\n".join(moves) + ("\n" if moves else ""))


main()
```
