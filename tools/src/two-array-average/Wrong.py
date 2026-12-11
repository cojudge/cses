import sys

# Naive attempt: always take both full prefixes.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
sys.stdout.write(f'{n} {n}\n')
