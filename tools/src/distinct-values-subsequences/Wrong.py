import sys
from collections import Counter
d = sys.stdin.buffer.read().split()
n = int(d[0])
w = 1
for c in Counter(d[1:1+n]).values():
    w = w * (c + 1) % (10**9 + 7)
print(w)
