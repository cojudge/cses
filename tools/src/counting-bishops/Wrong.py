import sys
from math import comb

# Plausible wrong solution: it counts all ways to choose the bishops'
# squares, ignoring that bishops on a common diagonal attack.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    answer = comb(n * n, k) % MOD if 0 <= k <= n * n else 0
    sys.stdout.write(str(answer) + "\n")
