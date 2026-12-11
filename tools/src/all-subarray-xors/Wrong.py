import sys
d = list(map(int, sys.stdin.read().split()))
n = d[0]
p = [0]
for x in d[1:n + 1]: p.append(p[-1] ^ x)
s = set(p)
vals = sorted({u ^ v for u in s for v in s})   # always includes 0 (and is slow)
print(len(vals)); print(' '.join(map(str, vals)))
