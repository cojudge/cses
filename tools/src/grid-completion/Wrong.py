import sys
from math import factorial
t = sys.stdin.read().split(); n = int(t[0]); g = t[1:1 + n]
fa = sum('A' not in r for r in g); fb = sum('B' not in r for r in g)
print(factorial(fa) * factorial(fb) % (10**9 + 7))   # ignores squares receiving both letters
