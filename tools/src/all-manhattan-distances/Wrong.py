import sys
d = list(map(int, sys.stdin.read().split())); n = d[0]; t = 0
for c in (sorted(d[1:2 * n + 1:2]), sorted(d[2:2 * n + 1:2])):
    p = 0
    for i, v in enumerate(c): t += v * i - p; p += v
t = (t + 2**63) % 2**64 - 2**63     # emulates signed 64-bit overflow
print(t)
