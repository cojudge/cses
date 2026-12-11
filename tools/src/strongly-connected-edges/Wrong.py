import sys

# Naive attempt: orient every edge from the smaller label to the larger
# one, which is acyclic (hence not strongly connected when n > 1).
data = list(map(int, sys.stdin.buffer.read().split()))
m = data[1]
out = []
pos = 2
for _ in range(m):
    a, b = data[pos], data[pos + 1]
    pos += 2
    out.append(f'{min(a, b)} {max(a, b)}')
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
