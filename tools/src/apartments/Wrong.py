import sys, bisect
d = sys.stdin.buffer.read().split()
n, m, k = int(d[0]), int(d[1]), int(d[2])
a = list(map(int, d[3:3+n]))
b = sorted(map(int, d[3+n:3+n+m]))
c = 0
for x in a:
    i = bisect.bisect_left(b, x - k)
    if i < m and b[i] <= x + k:
        c += 1
print(c)
