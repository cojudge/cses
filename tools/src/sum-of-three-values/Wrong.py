import sys
d = sys.stdin.buffer.read().split()
n, x = int(d[0]), int(d[1])
a = sorted(map(int, d[2:2+n]))
for i in range(n - 2):
    l, r = i + 1, n - 1
    while l < r:
        s = a[i] + a[l] + a[r]
        if s == x:
            print(i + 1, l + 1, r + 1)
            sys.exit()
        if s < x:
            l += 1
        else:
            r -= 1
print("IMPOSSIBLE")
