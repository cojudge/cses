import sys
d = list(map(int, sys.stdin.read().split()))
n = d[0]; a = d[1:n + 1]; out = []; r = 0
for x in a:          # prefix xor: ignores binomial parity
    r ^= x; out.append(r)
print(' '.join(map(str, out)))
