import sys
# counts maximal horizontal runs of floor, ignoring vertical connections
d = sys.stdin.read().split()
n = int(d[0])
c = 0
for row in d[2:2 + n]:
    c += len([x for x in row.split('#') if x])
print(c)
