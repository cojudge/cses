import sys

# Naive attempt: cities of degree at most one are reported (they are
# actually never articulation points in a connected graph with n > 1).
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
degree = [0] * (n + 1)
pos = 2
for _ in range(m):
    degree[data[pos]] += 1
    degree[data[pos + 1]] += 1
    pos += 2
cities = [str(i) for i in range(1, n + 1) if degree[i] <= 1]
sys.stdout.write(str(len(cities)) + '\n' + (' '.join(cities) + '\n' if cities else ''))
