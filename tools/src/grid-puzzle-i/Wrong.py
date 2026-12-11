import sys

# Plausible wrong solution: greedy row filling left to right,
# ignoring future column demands. It often still prints a grid
# (with wrong column sums) or fails on satisfiable instances.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    a = [int(v) for v in data[1:1 + n]]
    b = [int(v) for v in data[1 + n:1 + 2 * n]]
    need = b[:]
    grid = [['.'] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if a[i] > 0 and need[j] > 0:
                grid[i][j] = 'X'
                a[i] -= 1
                need[j] -= 1
    if any(need) or any(a):
        sys.stdout.write("-1\n")
    else:
        sys.stdout.write('\n'.join(''.join(r) for r in grid) + "\n")
