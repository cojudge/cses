import sys
d = sys.stdin.read().split(); n = int(d[0])
print(sum(int(d[2 + 2 * i]) for i in range(n)))   # never stops early
