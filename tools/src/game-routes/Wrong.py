import sys
# forgets the modulus
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]; ind = [0] * (n + 1)
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i]); adj[a].append(b); ind[b] += 1
w = [0] * (n + 1); w[1] = 1
q = [v for v in range(1, n + 1) if ind[v] == 0]
for v in q:
    for u in adj[v]:
        w[u] += w[v]; ind[u] -= 1
        if ind[u] == 0: q.append(u)
print(w[n])
