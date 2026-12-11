import sys

# Naive attempt: width plus height of the bounding box overestimates the
# diameter, because the extremes may come from different points.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
min_x = max_x = min_y = max_y = None
out = []
pos = 1
for _ in range(n):
    x, y = data[pos], data[pos + 1]
    pos += 2
    if min_x is None:
        min_x = max_x = x
        min_y = max_y = y
    else:
        min_x = min(min_x, x)
        max_x = max(max_x, x)
        min_y = min(min_y, y)
        max_y = max(max_y, y)
    out.append(str((max_x - min_x) + (max_y - min_y)))
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
