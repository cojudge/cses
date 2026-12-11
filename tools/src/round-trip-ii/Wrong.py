import sys
# treats any edge to an already visited city as closing a cycle
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m): adj[int(d[2 + 2 * i])].append(int(d[3 + 2 * i]))
vis = [False] * (n + 1); ne = [0] * (n + 1)
for r in range(1, n + 1):
    if vis[r]: continue
    vis[r] = True; path = [r]
    while path:
        v = path[-1]
        if ne[v] == len(adj[v]): path.pop(); continue
        u = adj[v][ne[v]]; ne[v] += 1
        if vis[u]:
            c = (path[path.index(u):] if u in path else [u] + path) + [u]
            print(len(c)); print(*c); sys.exit()
        vis[u] = True; path.append(u)
print('IMPOSSIBLE')
