import sys

# Naive attempt: the whole array is taken as one subarray, ignoring the
# benefit of splitting into k parts.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
total = sum(data[2:2 + n])
sys.stdout.write(str(total * total) + '\n')
