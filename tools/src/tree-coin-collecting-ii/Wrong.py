import sys
from collections import deque
# forgets that the branches from a and b can overlap when both attach to T at the same node
d = sys.stdin.buffer.read().split(); n, q = int(d[0]), int(d[1]); c = [0] + [int(x) for x in d[2:2 + n]]
adj = [[] for _ in range(n + 1)]; p = 2 + n
for _ in range(n - 1): a, b = int(d[p]), int(d[p + 1]); p += 2; adj[a].append(b); adj[b].append(a)
root = c.index(1, 1); par = [0] * (n + 1); dep = [0] * (n + 1); order = [root]; seen = [False] * (n + 1); seen[root] = True
for v in order:
    for u in adj[v]:
        if not seen[u]: seen[u] = True; par[u] = v; dep[u] = dep[v] + 1; order.append(u)
inT = c[:]
for v in reversed(order[1:]):
    if inT[v]: inT[par[v]] = 1
ET = sum(inT[1:]) - 1; att = [0] * (n + 1); dt = [0] * (n + 1)
for v in order:
    if inT[v]: att[v] = v
    else: att[v] = att[par[v]]; dt[v] = dt[par[v]] + 1
LOG = 18; up = [par[:]]; up[0][root] = root
for j in range(1, LOG): up.append([up[j - 1][up[j - 1][v]] for v in range(n + 1)])
def lca(x, y):
    if dep[x] < dep[y]: x, y = y, x
    for j in range(LOG - 1, -1, -1):
        if dep[x] - (1 << j) >= dep[y]: x = up[j][x]
    if x == y: return x
    for j in range(LOG - 1, -1, -1):
        if up[j][x] != up[j][y]: x, y = up[j][x], up[j][y]
    return up[0][x]
o = []
for _ in range(q):
    a, b = int(d[p]), int(d[p + 1]); p += 2; ab = dep[a] + dep[b] - 2 * dep[lca(a, b)]
    o.append(2 * (ET + dt[a] + dt[b]) - ab)
print('\n'.join(map(str, o)))
