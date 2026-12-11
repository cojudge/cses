import sys

# Naive attempt: always answer node 1.
data = list(map(int, sys.stdin.buffer.read().split()))
sys.stdout.write('1\n' if data else '')
