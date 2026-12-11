import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
best = cur = 0
for i in range(n):
    cur = max(0, cur + int(d[1 + i]))
    best = max(best, cur)
print(best)
