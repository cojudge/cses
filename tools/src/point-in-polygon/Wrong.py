import sys

# Naive attempt: test only the polygon's bounding box.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
xs = data[2:2 + 2 * n:2]
ys = data[3:2 + 2 * n:2]
min_x, max_x = min(xs), max(xs)
min_y, max_y = min(ys), max(ys)
out = []
pos = 2 + 2 * n
for _ in range(m):
    x, y = data[pos], data[pos + 1]
    pos += 2
    inside = min_x < x < max_x and min_y < y < max_y
    out.append('INSIDE' if inside else 'OUTSIDE')
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
