import sys

# Naive attempt: greedy row-by-row assignment of the cheapest free task.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
cost = [data[1 + i * n:1 + (i + 1) * n] for i in range(n)]
free = set(range(n))
total = 0
lines = []
for i in range(n):
    j = min(free, key=lambda task: cost[i][task])
    free.remove(j)
    total += cost[i][j]
    lines.append(f'{i + 1} {j + 1}')
sys.stdout.write(str(total) + '\n' + '\n'.join(lines) + '\n')
