import sys
from collections import deque
# repeatedly removes a BFS route without residual arcs (greedy, not maximum)
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [set() for _ in range(n + 1)]
for i in range(m): adj[int(d[2 + 2 * i])].add(int(d[3 + 2 * i]))
routes = []
while True:
    par = [0] * (n + 1); par[1] = -1; q = deque([1])
    while q:
        v = q.popleft()
        for u in sorted(adj[v]):
            if par[u] == 0: par[u] = v; q.append(u)
    if par[n] == 0: break
    r = [n]
    while r[-1] != 1: r.append(par[r[-1]])
    r.reverse()
    for a, b in zip(r, r[1:]): adj[a].discard(b)
    routes.append(r)
print(len(routes))
for r in routes: print(len(r)); print(*r)
