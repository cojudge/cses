import sys
d = sys.stdin.buffer.read().split()
n, x = int(d[0]), int(d[1])
a = list(map(int, d[2:2+n]))
pos = {v: i + 1 for i, v in enumerate(a)}
for i, v in enumerate(a):
    if x - v in pos:
        print(i + 1, pos[x - v])
        break
else:
    print("IMPOSSIBLE")
