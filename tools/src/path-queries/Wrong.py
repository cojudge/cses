import sys

# Naive attempt: precompute root-path sums once and ignore type 1 updates.
data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[0], data[1]
value = [0] + data[2:2 + n]
pos = 2 + n
adj = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = data[pos], data[pos + 1]
    pos += 2
    adj[a].append(b)
    adj[b].append(a)

root_sum = [0] * (n + 1)
parent = [0] * (n + 1)
parent[1] = -1
order = [1]
for u in order:
    root_sum[u] = value[u] + (root_sum[parent[u]] if parent[u] > 0 else 0)
    for v in adj[u]:
        if v != parent[u]:
            parent[v] = u
            order.append(v)

out = []
for _ in range(q):
    if data[pos] == 1:
        pos += 3  # update ignored
    else:
        out.append(str(root_sum[data[pos + 1]]))
        pos += 2
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
