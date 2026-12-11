import sys

# Naive attempt: only one of the two shoelace products is accumulated.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
xs = data[1::2][:n]
ys = data[2::2][:n]
total = 0
for i in range(n):
    total += xs[i] * ys[(i + 1) % n]
sys.stdout.write(str(abs(total)) + '\n')
