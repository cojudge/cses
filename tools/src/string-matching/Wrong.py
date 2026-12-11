import sys

# Naive attempt: built-in count, which skips overlapping occurrences.
lines = sys.stdin.buffer.read().split()
text = lines[0].decode()
pattern = lines[1].decode()
sys.stdout.write(str(text.count(pattern)) + '\n')
