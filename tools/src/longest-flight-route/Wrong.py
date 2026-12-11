import sys
from collections import deque
# BFS: finds a route with the fewest cities instead of the most
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m): adj[int(d[2 + 2 * i])].append(int(d[3 + 2 * i]))
par = [0] * (n + 1); par[1] = -1; q = deque([1])
while q:
    v = q.popleft()
    for u in adj[v]:
        if par[u] == 0: par[u] = v; q.append(u)
if par[n] == 0: print('IMPOSSIBLE')
else:
    r = [n]
    while r[-1] != 1: r.append(par[r[-1]])
    print(len(r)); print(*r[::-1])
