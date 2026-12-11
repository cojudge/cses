import sys

# Naive attempt: only acyclicity of the set is checked, ignoring
# whether its edges can jointly belong to a minimum spanning tree.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m, q = data[0], data[1], data[2]
edges = []
pos = 3
for _ in range(m):
    edges.append((data[pos], data[pos + 1]))
    pos += 3
out = []
for _ in range(q):
    s = data[pos]
    pos += 1
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    acyclic = True
    for _ in range(s):
        eid = data[pos] - 1
        pos += 1
        a, b = edges[eid]
        ra, rb = find(a), find(b)
        if ra == rb:
            acyclic = False
        else:
            parent[ra] = rb
    out.append('YES' if acyclic else 'NO')
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
