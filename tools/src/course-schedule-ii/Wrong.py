import sys
from collections import deque
import heapq

# Naive attempt: forward Kahn always taking the smallest available
# course (this minimizes the sequence lexicographically, not the
# positions of courses 1, 2, ... in order).
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
adj = [[] for _ in range(n + 1)]
indeg = [0] * (n + 1)
pos = 2
for _ in range(m):
    a, b = data[pos], data[pos + 1]
    pos += 2
    adj[a].append(b)
    indeg[b] += 1
heap = [i for i in range(1, n + 1) if indeg[i] == 0]
heapq.heapify(heap)
out = []
while heap:
    u = heapq.heappop(heap)
    out.append(str(u))
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            heapq.heappush(heap, v)
sys.stdout.write(' '.join(out) + '\n')
