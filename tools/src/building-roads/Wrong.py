import sys
# assumes the existing roads form a forest: needs n-1-m roads
d = sys.stdin.read().split()
n, m = int(d[0]), int(d[1])
k = max(0, n - 1 - m)
print(k)
for i in range(k):
    print(1, i + 2)
