import sys

# Plausible wrong solution: it outputs no reversals at all, which only
# works when the array is already sorted.
data = sys.stdin.buffer.read().split()
if data:
    sys.stdout.write("0\n")
