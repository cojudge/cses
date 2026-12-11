import sys
from bisect import bisect_right
d = list(map(int, sys.stdin.read().split())); n = d[0]
pr = sorted(zip(d[1::3], d[2::3], d[3::3]), key=lambda t: t[1]); ends = [t[1] for t in pr]
best = [0] * (n + 1)
for i, (a, b, p) in enumerate(pr):
    j = bisect_right(ends, a)   # allows sharing the boundary day
    j = min(j, i)
    best[i + 1] = max(best[i], best[j] + p)
print(best[n])
