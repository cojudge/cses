import sys
from math import gcd

# Plausible wrong solution: gcd of the whole array instead of the best pair.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    g = 0
    for tok in data[1:1 + n]:
        g = gcd(g, int(tok))
    sys.stdout.write(str(g) + "\n")
