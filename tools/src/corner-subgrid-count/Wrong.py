import sys

# Naive attempt: only 2x2 subgrids are counted.
data = sys.stdin.buffer.read().split()
n = int(data[0])
grid = [row.decode() for row in data[1:1 + n]]
count = 0
for r in range(n - 1):
    for c in range(n - 1):
        if (grid[r][c] == grid[r][c + 1] == grid[r + 1][c] == grid[r + 1][c + 1] == '1'):
            count += 1
sys.stdout.write(str(count) + '\n')
