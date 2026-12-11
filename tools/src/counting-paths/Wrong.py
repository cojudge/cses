import sys

# Naive attempt: only count path endpoints, never the interior of a path.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
count = [0] * (n + 1)
pos = 2 + 2 * (n - 1)
for i in range(m):
    a, b = data[pos + 2 * i], data[pos + 2 * i + 1]
    count[a] += 1
    count[b] += 1
sys.stdout.write(' '.join(str(count[i]) for i in range(1, n + 1)) + '\n')
