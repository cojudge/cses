import sys
# answers NO whenever c is an articulation point, without checking whether it separates a from b
sys.setrecursionlimit(10000)
d = sys.stdin.buffer.read().split(); n, m, q = int(d[0]), int(d[1]), int(d[2])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = int(d[3 + 2 * i]), int(d[4 + 2 * i]); adj[a].append((b, i)); adj[b].append((a, i))
tin = [-1] * (n + 1); low = [0] * (n + 1); cut = [False] * (n + 1); t = 0; pe = [-1] * (n + 1); it = [0] * (n + 1)
st = [1]; tin[1] = low[1] = 0; t = 1; ch1 = 0
while st:
    v = st[-1]
    if it[v] < len(adj[v]):
        u, e = adj[v][it[v]]; it[v] += 1
        if e == pe[v]: continue
        if tin[u] >= 0: low[v] = min(low[v], tin[u])
        else: tin[u] = low[u] = t; t += 1; pe[u] = e; st.append(u)
    else:
        st.pop()
        if st:
            p = st[-1]; low[p] = min(low[p], low[v])
            if p == 1: ch1 += 1
            elif low[v] >= tin[p]: cut[p] = True
cut[1] = ch1 > 1
base = 3 + 2 * m; o = []
for i in range(q):
    a, b, c = int(d[base + 3 * i]), int(d[base + 3 * i + 1]), int(d[base + 3 * i + 2])
    o.append('NO' if c in (a, b) or cut[c] else 'YES')
print('\n'.join(o))
