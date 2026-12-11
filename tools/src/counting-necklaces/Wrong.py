import sys
from math import gcd
# divides the reduced sum by n with integer division instead of a modular inverse
MOD = 10**9 + 7
n, m = map(int, sys.stdin.read().split())
pw = [1] * (n + 1)
for i in range(1, n + 1): pw[i] = pw[i - 1] * m % MOD
print(sum(pw[gcd(i, n)] for i in range(n)) % MOD // n)
