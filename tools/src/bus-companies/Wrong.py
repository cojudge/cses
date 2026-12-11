import sys
import heapq

# Naive attempt: each company is treated as a path through its cities in
# listed order, with the ticket price charged per hop along that path.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
costs = data[2:2 + m]
pos = 2 + m
adj = [[] for _ in range(n + 1)]
for company in range(m):
    k = data[pos]
    pos += 1
    cities = data[pos:pos + k]
    pos += k
    c = costs[company]
    for a, b in zip(cities, cities[1:]):
        adj[a].append((b, c))
        adj[b].append((a, c))

INF = 10 ** 30
dist = [INF] * (n + 1)
dist[1] = 0
pq = [(0, 1)]
while pq:
    d, u = heapq.heappop(pq)
    if d != dist[u]:
        continue
    for v, w in adj[u]:
        nd = d + w
        if nd < dist[v]:
            dist[v] = nd
            heapq.heappush(pq, (nd, v))
sys.stdout.write(' '.join(str(dist[i]) for i in range(1, n + 1)) + '\n')
