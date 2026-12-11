import sys
d = list(map(int, sys.stdin.read().split()))
n = d[0]; best = 0
for i in range(1, n + 1):          # O(n^2) brute force: too slow
    s = 0
    for j in range(i, n + 1):
        s ^= d[j]
        if s > best: best = s
print(best)
