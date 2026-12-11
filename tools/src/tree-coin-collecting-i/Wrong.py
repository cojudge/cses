import sys
from collections import deque

# Naive attempt: report only the distance from a to its nearest coin,
# ignoring where the walk must end up (b) and any coin on the a-b path.
data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[0], data[1]
coins = data[2:2 + n]
pos = 2 + n
adj = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = data[pos], data[pos + 1]
    pos += 2
    adj[a].append(b)
    adj[b].append(a)

dist = [-1] * (n + 1)
dq = deque()
for i in range(1, n + 1):
    if coins[i - 1] == 1:
        dist[i] = 0
        dq.append(i)
while dq:
    u = dq.popleft()
    for v in adj[u]:
        if dist[v] == -1:
            dist[v] = dist[u] + 1
            dq.append(v)

out = []
for _ in range(q):
    a = data[pos]
    pos += 2
    out.append(str(dist[a]))
sys.stdout.write('\n'.join(out) + '\n')
