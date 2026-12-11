import sys

# Naive attempt: only the single element ending at i is considered.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
sys.stdout.write(' '.join(['1'] * n) + '\n')
