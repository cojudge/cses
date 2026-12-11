import sys
# greedy colouring in node order (not optimal in general)
d = sys.stdin.read().split(); n, m = int(d[0]), int(d[1]); adj = [set() for _ in range(n)]
for i in range(m): a, b = int(d[2 + 2 * i]) - 1, int(d[3 + 2 * i]) - 1; adj[a].add(b); adj[b].add(a)
c = [0] * n
for v in range(n):
    used = {c[u] for u in adj[v] if c[u]}; k = 1
    while k in used: k += 1
    c[v] = k
print(max(c)); print(*c)
