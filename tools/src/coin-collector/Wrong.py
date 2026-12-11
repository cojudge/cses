import sys
# answers the richest single component, without following paths between components
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
k = [0] + [int(x) for x in d[2:2 + n]]
g = [[] for _ in range(n + 1)]; r = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = int(d[2 + n + 2 * i]), int(d[3 + n + 2 * i]); g[a].append(b); r[b].append(a)
seen = [False] * (n + 1); order = []
for s in range(1, n + 1):
    if seen[s]: continue
    seen[s] = True; st = [(s, 0)]
    while st:
        v, i = st.pop()
        if i < len(g[v]):
            st.append((v, i + 1)); u = g[v][i]
            if not seen[u]: seen[u] = True; st.append((u, 0))
        else: order.append(v)
c = [-1] * (n + 1); best = 0
for s in reversed(order):
    if c[s] >= 0: continue
    c[s] = s; t = 0; st = [s]
    while st:
        v = st.pop(); t += k[v]
        for u in r[v]:
            if c[u] < 0: c[u] = s; st.append(u)
    best = max(best, t)
print(best)
