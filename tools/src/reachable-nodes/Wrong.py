import sys

# Naive attempt: only direct successors are counted (plus the node itself).
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
outdegree = [0] * (n + 1)
pos = 2
m = data[1]
for _ in range(m):
    outdegree[data[pos]] += 1
    pos += 2
sys.stdout.write(' '.join(str(outdegree[i] + 1) for i in range(1, n + 1)) + '\n')
