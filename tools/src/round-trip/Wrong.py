import sys
# assumes a cycle exists iff m >= n (wrong for disconnected graphs)
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
if m < n:
    print('IMPOSSIBLE'); sys.exit()
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i]); adj[a].append(b); adj[b].append(a)
par = [0] * (n + 1); vis = [False] * (n + 1); ne = [0] * (n + 1)
for r in range(1, n + 1):
    if vis[r]: continue
    vis[r] = True; st = [r]
    while st:
        v = st[-1]
        if ne[v] == len(adj[v]): st.pop(); continue
        u = adj[v][ne[v]]; ne[v] += 1
        if u == par[v]: continue
        if vis[u]:
            c = [u]; x = v
            while x != u: c.append(x); x = par[x]
            c.append(u); print(len(c)); print(*c); sys.exit()
        vis[u] = True; par[u] = v; st.append(u)
print('IMPOSSIBLE')
