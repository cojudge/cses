import sys
from collections import deque
def main():
    d = sys.stdin.buffer.read().split(); it = iter(map(int, d))
    n, q = next(it), next(it)
    val = [0] + [next(it) for _ in range(n)]
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        a, b = next(it), next(it); adj[a].append(b); adj[b].append(a)
    par = [0] * (n + 1); dep = [0] * (n + 1); dq = deque([1]); seen = [False] * (n + 1); seen[1] = True
    while dq:
        v = dq.popleft()
        for u in adj[v]:
            if not seen[u]: seen[u] = True; par[u] = v; dep[u] = dep[v] + 1; dq.append(u)
    out = []
    for _ in range(q):      # walks the path naively: O(n) per query
        t, a, b = next(it), next(it), next(it)
        if t == 1: val[a] = b; continue
        r = 0
        while a != b:
            if dep[a] < dep[b]: a, b = b, a
            r = max(r, val[a]); a = par[a]
        out.append(max(r, val[a]))
    print('\n'.join(map(str, out)))
main()
