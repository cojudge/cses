import sys
from collections import deque

# Naive attempt: only cycles through node 1 are considered (BFS from 1),
# missing shorter cycles elsewhere in the graph.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
adj = [[] for _ in range(n + 1)]
pos = 2
for eid in range(m):
    a, b = data[pos], data[pos + 1]
    pos += 2
    adj[a].append((b, eid))
    adj[b].append((a, eid))

dist = [-1] * (n + 1)
parent_edge = [-1] * (n + 1)
dist[1] = 0
queue = deque([1])
answer = -1
while queue and answer == -1:
    u = queue.popleft()
    for v, eid in adj[u]:
        if dist[v] == -1:
            dist[v] = dist[u] + 1
            parent_edge[v] = eid
            queue.append(v)
        elif eid != parent_edge[u]:
            answer = dist[u] + dist[v] + 1
            break
sys.stdout.write(str(answer) + '\n')
