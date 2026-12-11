import sys
# checks degrees but not connectivity
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]; ind = [0] * (n + 1)
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i]); adj[a].append(b); ind[b] += 1
for v in range(1, n + 1):
    if len(adj[v]) - ind[v] != (1 if v == 1 else -1 if v == n else 0): print('IMPOSSIBLE'); sys.exit()
st = [1]; r = []
while st:
    v = st[-1]
    if adj[v]: st.append(adj[v].pop())
    else: r.append(st.pop())
print(*r[::-1])
