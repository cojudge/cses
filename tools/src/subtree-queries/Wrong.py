import sys

# Naive attempt: a subtree query just looks at the node itself.
data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[0], data[1]
value = [0] + data[2:2 + n]
pos = 2 + n + 2 * (n - 1) if n > 1 else 2 + n
out = []
for _ in range(q):
    if data[pos] == 1:
        value[data[pos + 1]] = data[pos + 2]
        pos += 3
    else:
        out.append(str(value[data[pos + 1]]))
        pos += 2
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
