import sys
from math import isqrt

# Plausible wrong solution: it only counts subsets of the elements
# that are themselves perfect squares, missing products of
# non-squares that combine into a square.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    xs = [int(v) for v in data[1:]]
    squares = sum(1 for x in xs if isqrt(x) * isqrt(x) == x)
    sys.stdout.write(str(pow(2, squares, MOD)) + "\n")
