import sys, heapq
# repeatedly sends parcels along the cheapest path WITHOUT residual (reverse) arcs
d = sys.stdin.buffer.read().split(); n, m, k = int(d[0]), int(d[1]), int(d[2])
adj = [[] for _ in range(n + 1)]; cap = []; to = []; cost = []
for i in range(m):
    a, b, r, c = (int(x) for x in d[3 + 4 * i:7 + 4 * i]); adj[a].append(len(to)); to.append(b); cap.append(r); cost.append(c)
src = {}
for a in range(1, n + 1):
    for e in adj[a]: src[e] = a
sent = 0; total = 0
while sent < k:
    dist = [None] * (n + 1); via = [-1] * (n + 1); dist[1] = 0; h = [(0, 1)]
    while h:
        dd, v = heapq.heappop(h)
        if dd > dist[v]: continue
        for e in adj[v]:
            if cap[e] > 0 and (dist[to[e]] is None or dd + cost[e] < dist[to[e]]):
                dist[to[e]] = dd + cost[e]; via[to[e]] = e; heapq.heappush(h, (dist[to[e]], to[e]))
    if dist[n] is None: break
    amt = k - sent; v = n
    while v != 1: amt = min(amt, cap[via[v]]); v = src[via[v]]
    v = n
    while v != 1: cap[via[v]] -= amt; v = src[via[v]]
    sent += amt; total += amt * dist[n]
print(-1 if sent < k else total)
