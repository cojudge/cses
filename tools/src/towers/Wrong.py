import sys
from bisect import bisect_left
d = sys.stdin.buffer.read().split()
n = int(d[0])
tops = []
for i in range(n):
    s = int(d[1 + i])
    j = bisect_left(tops, s)
    if j == len(tops):
        tops.append(s)
    else:
        tops[j] = s
print(len(tops))
