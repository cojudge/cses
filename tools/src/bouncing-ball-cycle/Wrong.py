import sys
from math import gcd

# Plausible wrong solution: it reports lcm(2A, 2B) steps (correct)
# but claims every visited step lands on a new cell, i.e. visited =
# steps, ignoring that cells are revisited.
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        n, m = int(data[idx]), int(data[idx + 1])
        idx += 2
        A, B = n - 1, m - 1
        g = gcd(A, B)
        steps = 2 * (A // g) * B
        out.append(f"{steps} {steps}")
    sys.stdout.write("\n".join(out) + "\n")
