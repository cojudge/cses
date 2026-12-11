import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
p = list(map(int, d[1:1+n]))
m = sum(p) // n
print(sum(abs(v - m) for v in p))
