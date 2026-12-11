import sys
d = sys.stdin.buffer.read().split()
n, t = int(d[0]), int(d[1])
k = list(map(int, d[2:2+n]))
lo, hi = 1, 10**9
while lo < hi:
    mid = (lo + hi) // 2
    if sum(mid // v for v in k) >= t:
        hi = mid
    else:
        lo = mid + 1
print(lo)
