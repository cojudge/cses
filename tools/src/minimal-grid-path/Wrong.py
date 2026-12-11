n = int(input())
g = [input() for _ in range(n)]
r = c = 0
out = [g[0][0]]
while (r, c) != (n - 1, n - 1):
    if r == n - 1:
        c += 1
    elif c == n - 1:
        r += 1
    elif g[r + 1][c] <= g[r][c + 1]:
        r += 1
    else:
        c += 1
    out.append(g[r][c])
print(''.join(out))
