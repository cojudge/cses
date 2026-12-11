import sys
from math import gcd

# Plausible wrong solution: it checks only divisibility by gcd(a, b)
# and forgets that x must also fit into container A.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        a, b, x = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        out.append('YES' if x % gcd(a, b) == 0 else 'NO')
    sys.stdout.write("\n".join(out) + "\n")
