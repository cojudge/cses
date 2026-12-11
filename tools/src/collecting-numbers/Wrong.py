import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
a = list(map(int, d[1:1+n]))
print(1 + sum(1 for i in range(n - 1) if a[i] > a[i + 1]))
