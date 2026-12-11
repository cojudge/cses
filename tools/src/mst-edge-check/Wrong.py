import sys

# Naive attempt: only the edges of one particular MST (Kruskal with ties
# broken by input order) are reported as usable.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
edges = []
pos = 2
for idx in range(m):
    edges.append((data[pos + 2], idx, data[pos], data[pos + 1]))
    pos += 3
parent = list(range(n + 1))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

chosen = [False] * m
for w, idx, a, b in sorted(edges):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[ra] = rb
        chosen[idx] = True
sys.stdout.write('\n'.join('YES' if c else 'NO' for c in chosen) + '\n')
