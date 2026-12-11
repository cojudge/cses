import sys
# only compares the pattern at the FIRST position where its first letter appears
d = sys.stdin.read().split(); s = d[0]; o = []
for p in d[2:2 + int(d[1])]:
    i = s.find(p[0])
    o.append('YES' if i >= 0 and s.startswith(p, i) else 'NO')
print('\n'.join(o))
