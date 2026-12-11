import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
print(len(set(d[1:1+n])))
