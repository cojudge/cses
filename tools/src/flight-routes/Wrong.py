import sys, heapq
# treats routes with the same price as one (dedupes prices)
d = sys.stdin.buffer.read().split()
n, m, k = int(d[0]), int(d[1]), int(d[2])
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b, c = int(d[3 + 3 * i]), int(d[4 + 3 * i]), int(d[5 + 3 * i]); adj[a].append((b, c))
seen = [set() for _ in range(n + 1)]
h = [(0, 1)]; res = []
while h and len(res) < k:
    x, v = heapq.heappop(h)
    if len(seen[v]) >= k or x in seen[v]: continue
    seen[v].add(x)
    if v == n: res.append(x)
    for u, c in adj[v]: heapq.heappush(h, (x + c, u))
print(*res)
