import sys
d = list(map(int, sys.stdin.read().split()))
n, k = d[0], d[1]; row = d[2:2 + n]
while len(row) > k:     # direct simulation: O(n^2), too slow
    row = [row[i] ^ row[i + 1] for i in range(len(row) - 1)]
print(' '.join(map(str, row)))
