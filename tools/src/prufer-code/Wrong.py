import sys
from collections import deque

# Naive attempt: leaves are taken from a FIFO queue instead of always
# taking the smallest current leaf.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
code = data[1:1 + max(n - 2, 0)]
degree = [1] * (n + 1)
for c in code:
    degree[c] += 1
leaves = deque(i for i in range(1, n + 1) if degree[i] == 1)
edges = []
for c in code:
    leaf = leaves.popleft()
    edges.append(f'{leaf} {c}')
    degree[leaf] -= 1
    degree[c] -= 1
    if degree[c] == 1:
        leaves.append(c)
a, b = leaves.popleft(), leaves.popleft()
edges.append(f'{a} {b}')
sys.stdout.write('\n'.join(edges) + '\n')
