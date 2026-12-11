import sys


def cross(o, a, b):
    # (a - o) x (b - o), computed with exact integer arithmetic.
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    points = [(data[1 + 2 * i], data[2 + 2 * i]) for i in range(n)]
    points.sort()

    # Monotone chain: build the lower chain left-to-right and the upper
    # chain right-to-left. A point is popped only on a strict right turn
    # (cross < 0); collinear points (cross == 0) are kept, so points lying
    # along a hull edge are part of the output, as required.
    lower = []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) < 0:
            lower.pop()
        lower.append(p)

    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) < 0:
            upper.pop()
        upper.append(p)

    # The last point of each chain is the first point of the other one.
    hull = lower[:-1] + upper[:-1]

    out = [str(len(hull))]
    out.extend(f'{x} {y}' for x, y in hull)
    sys.stdout.write('\n'.join(out) + '\n')


main()
