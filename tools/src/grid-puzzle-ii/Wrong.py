import sys

# Plausible wrong solution: greedy by coin value across the whole
# grid, ignoring that row/column quotas must be met exactly.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    a = [int(v) for v in data[1:1 + n]]
    b = [int(v) for v in data[1 + n:1 + 2 * n]]
    vals = [int(v) for v in data[1 + 2 * n:1 + 2 * n + n * n]]
    cells = []
    for i in range(n):
        for j in range(n):
            cells.append((vals[i * n + j], i, j))
    cells.sort(reverse=True)
    grid = [['.'] * n for _ in range(n)]
    row_need = a[:]
    col_need = b[:]
    total = 0
    for v, i, j in cells:
        if row_need[i] > 0 and col_need[j] > 0:
            grid[i][j] = 'X'
            row_need[i] -= 1
            col_need[j] -= 1
            total += v
    if any(row_need) or any(col_need):
        sys.stdout.write("-1\n")
    else:
        sys.stdout.write(str(total) + "\n" + '\n'.join(''.join(r) for r in grid) + "\n")
