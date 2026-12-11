import sys

# Naive attempt: pair up consecutive leaves by label order (disjoint
# pairs), which can leave a middle tree edge uncovered.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
degree = [0] * (n + 1)
pos = 1
for _ in range(n - 1):
    degree[data[pos]] += 1
    degree[data[pos + 1]] += 1
    pos += 2
leaves = [i for i in range(1, n + 1) if degree[i] == 1]
if n == 1:
    leaves = [1]
k = (len(leaves) + 1) // 2
pairs = []
for i in range(0, len(leaves) - 1, 2):
    pairs.append((leaves[i], leaves[i + 1]))
if len(leaves) % 2 == 1 and len(leaves) > 1:
    pairs.append((leaves[-1], leaves[0]))
out = [str(k)] + [f'{a} {b}' for a, b in pairs]
sys.stdout.write('\n'.join(out) + '\n')
