import sys

# Naive attempt: repeat one character, giving only length-many distinct
# subsequences (far from minimal for most n).
n = int(sys.stdin.buffer.read().split()[0])
sys.stdout.write('0' * n + '\n')
