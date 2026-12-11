import sys
d = list(map(int, sys.stdin.read().split())); n, x = d[0], d[1]
w = sorted(d[2:2 + n]); i, j, rides = 0, n - 1, 0
while i <= j:              # at most two people per ride: wrong
    if i < j and w[i] + w[j] <= x: i += 1
    j -= 1; rides += 1
print(rides)
