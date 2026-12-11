import sys

# Plausible wrong solution: it outputs all ones, whose pairwise sums
# are all two regardless of the given list B.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    sys.stdout.write(' '.join(['1'] * n) + "\n")
