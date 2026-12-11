import sys
d = list(map(int, sys.stdin.read().split()))
best = 0
for x in d[1:d[0] + 1]:      # greedy over raw values, no basis reduction
    best = max(best, best ^ x)
print(best)
