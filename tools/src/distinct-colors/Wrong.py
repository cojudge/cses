import sys

# Naive attempt: report subtree sizes instead of distinct-color counts.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
pos = 1 + n
adj = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = data[pos], data[pos + 1]
    pos += 2
    adj[a].append(b)
    adj[b].append(a)

parent = [0] * (n + 1)
parent[1] = -1
order = [1]
for u in order:
    for v in adj[u]:
        if v != parent[u]:
            parent[v] = u
            order.append(v)

size = [1] * (n + 1)
for u in reversed(order):
    if parent[u] > 0:
        size[parent[u]] += size[u]
sys.stdout.write(' '.join(str(size[i]) for i in range(1, n + 1)) + '\n')
