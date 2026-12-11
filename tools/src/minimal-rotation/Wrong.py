import sys

# Naive attempt: sorting the characters is not a rotation of the string.
s = sys.stdin.buffer.read().split()[0].decode()
sys.stdout.write(''.join(sorted(s)) + '\n')
