import sys, heapq
# shortest route first, then halve its most expensive flight (greedy, wrong)
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b, c = int(d[2 + 3 * i]), int(d[3 + 3 * i]), int(d[4 + 3 * i]); adj[a].append((b, c))
dist = [float('inf')] * (n + 1); best = [0] * (n + 1); dist[1] = 0
h = [(0, 1)]
while h:
    x, v = heapq.heappop(h)
    if x > dist[v]: continue
    for u, c in adj[v]:
        if x + c < dist[u]:
            dist[u] = x + c; best[u] = max(best[v], c); heapq.heappush(h, (x + c, u))
print(dist[n] - best[n] + best[n] // 2)
