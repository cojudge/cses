import sys
d = list(map(int, sys.stdin.read().split())); n = d[0]
h = []; v = []
for i in range(n):
    s = d[1 + 4 * i: 5 + 4 * i]
    (h if s[1] == s[3] else v).append(s)
# O(H * V) brute force: too slow
print(sum(1 for a in h for b in v if a[0] < b[0] < a[2] and b[1] < a[1] < b[3]))
