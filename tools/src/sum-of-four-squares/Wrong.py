import sys
from math import isqrt

# Plausible wrong solution: greedily peel off the largest square three
# times and dump whatever is left as the fourth number (not squared).
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    for i in range(t):
        n = int(data[1 + i])
        a = isqrt(n)
        rem = n - a * a
        b = isqrt(rem)
        rem -= b * b
        c = isqrt(rem)
        rem -= c * c
        out.append(f"{a} {b} {c} {rem}")
    sys.stdout.write("\n".join(out) + "\n")
