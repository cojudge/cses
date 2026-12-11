import sys

# Naive attempt: keep the orientation given in the input, which may
# already contain a directed cycle.
data = list(map(int, sys.stdin.buffer.read().split()))
m = data[1]
out = []
pos = 2
for _ in range(m):
    out.append(f'{data[pos]} {data[pos + 1]}')
    pos += 2
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
