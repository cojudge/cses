import sys

# Naive attempt: only the two endpoint cities are certainly visited.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
sys.stdout.write(f'2\n1 {n}\n')
