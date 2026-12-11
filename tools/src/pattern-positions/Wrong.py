import sys
# reports the LAST occurrence instead of the first
d = sys.stdin.read().split(); s = d[0]; o = []
for p in d[2:2 + int(d[1])]:
    i = s.rfind(p); o.append(str(i + 1 if i >= 0 else -1))
print('\n'.join(o))
