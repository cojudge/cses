import sys

# Naive attempt: only the first mask position is evaluated.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
a = data[2:2 + n]
b = data[2 + n:2 + n + m]
sys.stdout.write(str(a[0] * b[m - 1]) + '\n')
