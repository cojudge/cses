import sys

# Naive attempt: standard monotone chain that also pops collinear points,
# so it reports only the hull corners and misses points on hull edges.
def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
points = sorted({(data[1 + 2 * i], data[2 + 2 * i]) for i in range(n)})

lower = []
for p in points:
    while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
        lower.pop()
    lower.append(p)
upper = []
for p in reversed(points):
    while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
        upper.pop()
    upper.append(p)
hull = lower[:-1] + upper[:-1]

out = [str(len(hull))] + [f'{x} {y}' for x, y in hull]
sys.stdout.write('\n'.join(out) + '\n')
