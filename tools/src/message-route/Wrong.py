import sys
# DFS route: valid route but usually not the shortest
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i]); adj[a].append(b); adj[b].append(a)
par = [0] * (n + 1); par[1] = -1; st = [1]
while st:
    v = st.pop()
    for u in adj[v]:
        if par[u] == 0:
            par[u] = v; st.append(u)
if par[n] == 0:
    print('IMPOSSIBLE')
else:
    r = []; v = n
    while v != -1: r.append(v); v = par[v]
    print(len(r)); print(*r[::-1])
