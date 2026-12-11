import sys
# Kahn's algorithm without the cycle check: appends the stuck courses at the end
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]; ind = [0] * (n + 1)
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i]); adj[a].append(b); ind[b] += 1
o = [v for v in range(1, n + 1) if ind[v] == 0]; i = 0
while i < len(o):
    v = o[i]; i += 1
    for u in adj[v]:
        ind[u] -= 1
        if ind[u] == 0: o.append(u)
s = set(o)
print(*(o + [v for v in range(1, n + 1) if v not in s]))
