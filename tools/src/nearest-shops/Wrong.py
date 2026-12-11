import sys
from collections import deque
# plain multi-source BFS: a city with a shop gets distance 0 instead of the nearest OTHER shop
d = sys.stdin.buffer.read().split(); n, m, k = int(d[0]), int(d[1]), int(d[2]); shops = [int(x) for x in d[3:3 + k]]
adj = [[] for _ in range(n + 1)]
for i in range(m): a, b = int(d[3 + k + 2 * i]), int(d[4 + k + 2 * i]); adj[a].append(b); adj[b].append(a)
dist = [-1] * (n + 1); q = deque(shops)
for s in shops: dist[s] = 0
while q:
    v = q.popleft()
    for u in adj[v]:
        if dist[u] < 0: dist[u] = dist[v] + 1; q.append(u)
print(*dist[1:])
