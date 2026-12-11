import sys
from collections import deque
d = list(map(int, sys.stdin.buffer.read().split())); n, m, q = d[0], d[1], d[2]
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = d[3 + 2 * i], d[4 + 2 * i]; adj[a].append(b); adj[b].append(a)
out = []; cache = {}
for i in range(q):
    a, b, x = d[3 + 2 * m + 3 * i: 6 + 2 * m + 3 * i]
    if a not in cache:
        dist = [-1] * (n + 1); dist[a] = 0; dq = deque([a])
        while dq:
            v = dq.popleft()
            for u in adj[v]:
                if dist[u] < 0: dist[u] = dist[v] + 1; dq.append(u)
        cache[a] = dist
    # ignores parity: plain shortest distance
    out.append('YES' if cache[a][b] <= x else 'NO')
print('\n'.join(out))
