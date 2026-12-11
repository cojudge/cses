import sys
d = list(map(int, sys.stdin.read().split()))
# counts distinct elements plus zero: ignores combinations
print(len(set(d[1:d[0] + 1]) | {0}))
