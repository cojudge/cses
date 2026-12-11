import sys
from math import isqrt
# assumes every non-triangular number is a sum of two triangle numbers
d = sys.stdin.read().split()
print('\n'.join('1' if isqrt(8 * int(v) + 1) ** 2 == 8 * int(v) + 1 else '2' for v in d[1:1 + int(d[0])]))
