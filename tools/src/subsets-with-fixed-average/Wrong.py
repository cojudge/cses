import sys

# Naive attempt: only singletons equal to a are counted.
data = list(map(int, sys.stdin.buffer.read().split()))
a = data[1]
xs = data[2:]
sys.stdout.write(str(sum(1 for v in xs if v == a)) + '\n')
