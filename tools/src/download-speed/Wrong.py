import sys
# augmenting paths without reverse (residual) edges
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]; cap = []; to = []
for i in range(m):
    a, b, c = int(d[2 + 3 * i]), int(d[3 + 3 * i]), int(d[4 + 3 * i]); adj[a].append(len(to)); to.append(b); cap.append(c)
f = 0
while n > 1:
    via = [-1] * (n + 1); via[1] = -2; st = [1]
    while st and via[n] == -1:
        v = st.pop()
        for e in adj[v]:
            if cap[e] > 0 and via[to[e]] == -1: via[to[e]] = e; st.append(to[e])
    if via[n] == -1: break
    path = []; v = n
    while v != 1:
        e = via[v]; path.append(e)
        v = next(u for u in range(1, n + 1) if e in adj[u])
    p = min(cap[e] for e in path)
    for e in path: cap[e] -= p
    f += p
print(f)
