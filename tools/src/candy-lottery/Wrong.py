import sys

# Plausible wrong solution: it prints the expected candies of a single
# child instead of the expected maximum over all children.
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    sys.stdout.write(f"{(k + 1) / 2:.6f}\n")
