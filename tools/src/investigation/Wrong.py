import sys, heapq
# keeps only the flight count of the first cheapest route found for both min and max
MOD = 10**9 + 7
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b, c = int(d[2 + 3 * i]), int(d[3 + 3 * i]), int(d[4 + 3 * i]); adj[a].append((b, c))
dist = [float('inf')] * (n + 1); cnt = [0] * (n + 1); fl = [0] * (n + 1)
dist[1] = 0; cnt[1] = 1; h = [(0, 1)]
while h:
    x, v = heapq.heappop(h)
    if x > dist[v]: continue
    for u, c in adj[v]:
        if x + c < dist[u]:
            dist[u] = x + c; cnt[u] = cnt[v]; fl[u] = fl[v] + 1; heapq.heappush(h, (x + c, u))
        elif x + c == dist[u]:
            cnt[u] = (cnt[u] + cnt[v]) % MOD
print(dist[n], cnt[n], fl[n], fl[n])
