import sys

# Plausible wrong solution: it outputs all odd numbers followed by all
# even numbers, which is beautiful but usually not lexicographically
# smallest (and is not even beautiful for small n).
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    perm = list(range(1, n + 1, 2)) + list(range(2, n + 1, 2))
    sys.stdout.write(' '.join(map(str, perm)) + "\n")
