n, k = map(int, input().split())
c = list(range(1, n + 1))
i = 0
out = []
while c:
    i = (i + k) % n
    out.append(c.pop(i % len(c)))
    if c:
        i %= len(c)
print(' '.join(map(str, out)))
