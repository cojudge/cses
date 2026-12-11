import sys
# labels weakly connected components (ignores edge directions)
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i]); adj[a].append(b); adj[b].append(a)
lab = [0] * (n + 1); k = 0
for s in range(1, n + 1):
    if lab[s]: continue
    k += 1; lab[s] = k; st = [s]
    while st:
        v = st.pop()
        for u in adj[v]:
            if not lab[u]: lab[u] = k; st.append(u)
print(k); print(*lab[1:])
