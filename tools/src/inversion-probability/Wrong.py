import sys

# Plausible wrong solution: it assumes every pair is an inversion with
# probability one half, regardless of the ranges r[i].
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    expected = n * (n - 1) / 4
    sys.stdout.write(f"{expected:.6f}\n")
