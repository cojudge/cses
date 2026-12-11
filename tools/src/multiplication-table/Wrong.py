import sys

# Plausible wrong solution: it prints half of the largest entry,
# confusing the middle entry's rank with its value.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    sys.stdout.write(str((n * n) // 2) + "\n")
