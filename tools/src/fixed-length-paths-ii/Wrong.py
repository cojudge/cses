import sys
from collections import deque
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    two = len(d) == 3 + 2 * (n - 1)
    lo, hi = (d[1], d[2]) if two else (d[1], d[1])
    e = d[3:] if two else d[2:]
    adj = [[] for _ in range(n + 1)]
    for i in range(n - 1):
        a, b = e[2 * i], e[2 * i + 1]; adj[a].append(b); adj[b].append(a)
    total = 0
    for s in range(1, n + 1):      # BFS from every node: O(n^2), too slow
        dist = [-1] * (n + 1); dist[s] = 0; q = deque([s])
        while q:
            v = q.popleft()
            for u in adj[v]:
                if dist[u] < 0: dist[u] = dist[v] + 1; q.append(u)
        total += sum(1 for x in dist[1:] if lo <= x <= hi)
    print(total // 2)
main()
