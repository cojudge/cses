n, x = map(int, input().split())
h = list(map(int, input().split()))
s = list(map(int, input().split()))
items = sorted(zip(h, s), key=lambda t: -t[1] / t[0])
tot = 0
for p, g in items:
    if p <= x:
        x -= p
        tot += g
print(tot)
