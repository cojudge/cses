import sys
d = sys.stdin.buffer.read().split()
x, n = int(d[0]), int(d[1])
import bisect
s = [0, x]
out = []
for i in range(n):
    p = int(d[2 + i])
    j = bisect.bisect(s, p)
    s.insert(j, p)
    out.append(max(s[j] - s[j-1], s[j+1] - s[j]))
print(' '.join(map(str, out)))
