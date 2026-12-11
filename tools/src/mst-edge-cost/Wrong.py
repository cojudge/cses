import sys

# Naive attempt: the unconstrained MST cost is reported for every edge.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
edges = []
pos = 2
for _ in range(m):
    edges.append((data[pos + 2], data[pos], data[pos + 1]))
    pos += 3
parent = list(range(n + 1))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

total = 0
for w, a, b in sorted(edges):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[ra] = rb
        total += w
sys.stdout.write('\n'.join([str(total)] * m) + '\n')
