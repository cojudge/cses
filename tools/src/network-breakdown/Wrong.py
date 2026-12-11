import sys

# Naive attempt: the initial graph's component count is printed for
# every breakdown, ignoring the breakdowns themselves.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m, k = data[0], data[1], data[2]
parent = list(range(n + 1))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

components = n
pos = 3
for _ in range(m):
    a, b = find(data[pos]), find(data[pos + 1])
    pos += 2
    if a != b:
        parent[a] = b
        components -= 1
sys.stdout.write(' '.join([str(components)] * k) + '\n')
