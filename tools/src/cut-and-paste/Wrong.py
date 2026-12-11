import sys

# Naive attempt: the operations are ignored and the string is unchanged.
data = sys.stdin.buffer.read().split()
s = data[2].decode() if len(data) > 2 else ''
sys.stdout.write(s + '\n')
