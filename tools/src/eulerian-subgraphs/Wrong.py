import sys

# Naive attempt: the +1 in the exponent assumes one component, which is
# wrong when the graph is disconnected.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
sys.stdout.write(str(pow(2, m - n + 1, 1000000007)) + '\n')
