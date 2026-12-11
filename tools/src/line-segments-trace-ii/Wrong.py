import sys
d = list(map(int, sys.stdin.read().split())); n, m = d[0], d[1]
best = [-1] * (m + 1)
for i in range(n):        # O(total segment length): too slow for long segments
    x1, y1, x2, y2 = d[2 + 4 * i: 6 + 4 * i]; s = (y2 - y1) // (x2 - x1)
    for x in range(x1, x2 + 1):
        v = y1 + s * (x - x1)
        if v > best[x]: best[x] = v
print(' '.join(map(str, best)))
