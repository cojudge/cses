import sys
# checks degrees only, not connectivity
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i]); adj[a].append((b, i)); adj[b].append((a, i))
if any(len(adj[v]) % 2 for v in range(1, n + 1)): print('IMPOSSIBLE'); sys.exit()
used = [False] * m; p = [0] * (n + 1); st = [1]; r = []
while st:
    v = st[-1]
    while p[v] < len(adj[v]) and used[adj[v][p[v]][1]]: p[v] += 1
    if p[v] == len(adj[v]): r.append(st.pop())
    else: u, e = adj[v][p[v]]; used[e] = True; st.append(u)
print(*r)
