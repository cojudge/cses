import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]

    # Line i: y = intercept + slope * x. Keep the highest intercept per slope.
    best_intercept = {}
    for i in range(n):
        y1, y2 = data[2 + 2 * i], data[3 + 2 * i]
        slope = (y2 - y1) // m
        if best_intercept.get(slope, -1) < y1:
            best_intercept[slope] = y1

    # Upper hull, slopes increasing. Line (s2, b2) is useless when the
    # intersection of lines 1 and 3 is not to the right of that of lines 1 and 2.
    hull = []
    for slope, intercept in sorted(best_intercept.items()):
        while len(hull) >= 2:
            (s1, b1), (s2, b2) = hull[-2], hull[-1]
            if (b1 - intercept) * (s2 - s1) <= (b1 - b2) * (slope - s1):
                hull.pop()
            else:
                break
        hull.append((slope, intercept))

    result = []
    j = 0
    for x in range(m + 1):
        while j + 1 < len(hull) and hull[j + 1][0] * x + hull[j + 1][1] >= hull[j][0] * x + hull[j][1]:
            j += 1
        result.append(hull[j][0] * x + hull[j][1])
    sys.stdout.write(' '.join(map(str, result)) + '\n')


main()
