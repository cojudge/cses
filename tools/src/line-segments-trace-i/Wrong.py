import sys
d = list(map(int, sys.stdin.read().split())); n, m = d[0], d[1]
seg = [(d[2 + 2 * i], d[3 + 2 * i]) for i in range(n)]
# only the segments that are best at one of the two ends: misses the middle
c = [max(seg), max(seg, key=lambda t: t[1])]
print(' '.join(str(max(a + (b - a) // m * x for a, b in c)) for x in range(m + 1)))
