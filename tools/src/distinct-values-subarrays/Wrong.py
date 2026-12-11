import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
last = {}
start = 0
total = 0
for i in range(n):
    v = d[1 + i]
    if v in last:
        start = last[v] + 1
    last[v] = i
    total += i - start + 1
print(total)
