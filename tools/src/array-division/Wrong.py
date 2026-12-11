import sys
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1])
x = list(map(int, d[2:2+n]))
print(max(max(x), -(-sum(x) // k)))
