import sys, heapq
d = sys.stdin.buffer.read().split()
n = int(d[0])
a = [int(v) for v in d[1:1+2*n:2]]
b = [int(v) for v in d[2:2+2*n:2]]
order = sorted(range(n), key=lambda i: a[i])
h = []
room = [0] * n
k = 0
for i in order:
    if h and h[0][0] <= a[i]:
        _, r = heapq.heappop(h)
    else:
        k += 1
        r = k
    room[i] = r
    heapq.heappush(h, (b[i], r))
print(k)
print(' '.join(map(str, room)))
