import sys
d = list(map(int, sys.stdin.read().split())); n = d[0]
# sums the areas: counts overlaps more than once
print(sum((d[3 + 4 * i] - d[1 + 4 * i]) * (d[4 + 4 * i] - d[2 + 4 * i]) for i in range(n)))
