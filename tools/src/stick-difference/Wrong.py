import sys

# Naive attempt: report the initial max-min difference for every k,
# ignoring cuts entirely.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
a = data[2:2 + n]
diff = max(a) - min(a)
sys.stdout.write(' '.join([str(diff)] * m) + '\n')
