import sys

# Naive attempt: only subsets of the first half are counted.
data = list(map(int, sys.stdin.buffer.read().split()))
n, x = data[0], data[1]
half = data[2:2 + n // 2]
sums = [0]
for v in half:
    sums += [s + v for s in sums]
sys.stdout.write(str(sums.count(x)) + '\n')
