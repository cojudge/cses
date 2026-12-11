import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
iv = sorted((int(d[1+2*i]), int(d[2+2*i])) for i in range(n))
# wrong: count only how many overlap the first interval
c = sum(1 for a, b in iv if a < iv[0][1])
print(c)
