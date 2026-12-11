import sys
from math import isqrt

# Plausible wrong solution: it assumes every square whose area is at
# least k automatically contains all k letters.
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    min_side = isqrt(k)
    if min_side * min_side < k:
        min_side += 1
    answer = sum((n - s + 1) ** 2 for s in range(min_side, n + 1))
    sys.stdout.write(str(answer) + "\n")
