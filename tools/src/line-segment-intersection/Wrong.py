import sys

# Naive attempt: only proper crossings count; touching and collinear
# overlaps are missed.
data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
out = []
pos = 1
for _ in range(t):
    x1, y1, x2, y2, x3, y3, x4, y4 = data[pos:pos + 8]
    pos += 8

    def orient(ax, ay, bx, by, cx, cy):
        c = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
        return (c > 0) - (c < 0)

    o1 = orient(x1, y1, x2, y2, x3, y3)
    o2 = orient(x1, y1, x2, y2, x4, y4)
    o3 = orient(x3, y3, x4, y4, x1, y1)
    o4 = orient(x3, y3, x4, y4, x2, y2)
    out.append('YES' if o1 * o2 < 0 and o3 * o4 < 0 else 'NO')
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
