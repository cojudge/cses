import sys
d = list(map(int, sys.stdin.read().split())); n = d[0]
p = sorted(zip(d[1::2], d[2::2]))
# only compares neighbours in x order: misses many closest pairs
print(min((p[i][0] - p[i + 1][0]) ** 2 + (p[i][1] - p[i + 1][1]) ** 2 for i in range(n - 1)))
