import sys, heapq
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1])
mv = sorted((int(d[2+2*i+1]), int(d[2+2*i])) for i in range(n))
h = [0] * k
c = 0
for e, s in mv:
    if h[0] <= s:
        heapq.heapreplace(h, e)
        c += 1
print(c)
