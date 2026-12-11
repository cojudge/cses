import sys
# "prefer one" greedy but started with n ones instead of n zeros: gets stuck early
n = int(sys.stdin.read())
tot = 1 << n; mask = tot - 1
seen = {mask}; s = ['1'] * n; w = mask
for _ in range(tot - 1):
    o = ((w << 1) | 1) & mask
    w = o if o not in seen else (w << 1) & mask
    s.append('1' if w == o else '0'); seen.add(w)
print(''.join(s))
