import sys, math
d = sys.stdin.buffer.read().split()
n = int(d[0])
cnt = {0: 1}
p = 0
for i in range(n):
    p += int(d[1 + i])
    r = int(math.fmod(p, n))      # truncated remainder: negative for negative sums
    cnt[r] = cnt.get(r, 0) + 1
print(sum(c * (c - 1) // 2 for c in cnt.values()))
