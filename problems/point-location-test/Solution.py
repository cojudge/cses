import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    t = data[0]
    out = []
    pos = 1
    for _ in range(t):
        x1, y1, x2, y2, x3, y3 = data[pos:pos + 6]
        pos += 6
        # Cross product of (p2 - p1) and (p3 - p1). Python integers are
        # exact at any size, which matters here: coordinates up to 10^9
        # make the products reach about 4 * 10^18.
        cross = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        if cross > 0:
            out.append('LEFT')
        elif cross < 0:
            out.append('RIGHT')
        else:
            out.append('TOUCH')
    sys.stdout.write('\n'.join(out) + ('\n' if out else ''))


main()
