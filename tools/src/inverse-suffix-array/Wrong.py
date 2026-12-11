import sys
# gives every suffix a new letter: only works when n <= 26
d = sys.stdin.read().split(); n = int(d[0]); sa = [int(v) - 1 for v in d[1:1 + n]]
if n > 26: print(-1)
else:
    s = [''] * n
    for i, p in enumerate(sa): s[p] = chr(97 + i)
    print(''.join(s))
