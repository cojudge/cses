import sys, heapq
# only tracks 0..k-1 and assumes the mex is at most k-1
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1]); x = [min(int(v), k) for v in d[2:2 + n]]
c = [0] * (k + 1); h = list(range(k)); o = []
for i in range(n):
    c[x[i]] += 1
    if i >= k:
        c[x[i - k]] -= 1
        if c[x[i - k]] == 0 and x[i - k] < k: heapq.heappush(h, x[i - k])
    if i >= k - 1:
        while h and c[h[0]]: heapq.heappop(h)
        o.append(h[0] if h else k - 1)
print(*o)
