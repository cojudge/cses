import sys

# Naive attempt: only 2x2 subgrids (adjacent rows and columns) are checked.
data = sys.stdin.buffer.read().split()
n, k = int(data[0]), int(data[1])
grid = [row.decode() for row in data[2:2 + n]]
found = [False] * k
for r in range(n - 1):
    for c in range(n - 1):
        ch = grid[r][c]
        if ch == grid[r][c + 1] == grid[r + 1][c] == grid[r + 1][c + 1]:
            found[ord(ch) - 65] = True
sys.stdout.write('\n'.join('YES' if f else 'NO' for f in found[:k]) + ('\n' if k else ''))
