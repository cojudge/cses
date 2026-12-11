import sys

# Naive attempt: office in every other city along a DFS order, ignoring
# the required pairwise distance d.
data = list(map(int, sys.stdin.buffer.read().split()))
n, d = data[0], data[1]
adj = [[] for _ in range(n + 1)]
pos = 2
for _ in range(n - 1):
    a, b = data[pos], data[pos + 1]
    pos += 2
    adj[a].append(b)
    adj[b].append(a)
order = []
stack = [1]
parent = [0] * (n + 1)
parent[1] = -1
while stack:
    u = stack.pop()
    order.append(u)
    for v in adj[u]:
        if v != parent[u]:
            parent[v] = u
            stack.append(v)
chosen = [str(order[i]) for i in range(0, len(order), 2)]
sys.stdout.write(str(len(chosen)) + '\n' + ' '.join(chosen) + '\n')
