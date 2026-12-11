import sys

# Naive attempt: the whole vertex set is output as one path in label
# order, ignoring whether consecutive edges exist.
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
sys.stdout.write('YES\n' + str(n) + ' ' + ' '.join(str(i) for i in range(1, n + 1)) + '\n0\n')
