import sys

# Plausible wrong solution: it counts every possible split (2^(n-1)
# of them), ignoring the requirement that each segment must consist
# of distinct values.
MOD = 1_000_000_007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    sys.stdout.write(str(pow(2, n - 1, MOD)) + "\n")
