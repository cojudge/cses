import sys

# Naive attempt: one flight per request, ignoring sharing and cycles.
data = list(map(int, sys.stdin.buffer.read().split()))
sys.stdout.write(str(data[1]) + '\n')
