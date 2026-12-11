import sys
d = sys.stdin.read().split()
n = int(d[0]); r = 0
for x in d[1:n + 1]: r ^= int(x)   # xor of everything: ignores binomial parity
print(r)
