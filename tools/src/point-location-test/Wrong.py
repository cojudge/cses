import sys

# Naive attempt: left and right are swapped (sign convention flipped).
data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
out = []
pos = 1
for _ in range(t):
    x1, y1, x2, y2, x3, y3 = data[pos:pos + 6]
    pos += 6
    cross = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
    out.append('RIGHT' if cross > 0 else 'LEFT' if cross < 0 else 'TOUCH')
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
