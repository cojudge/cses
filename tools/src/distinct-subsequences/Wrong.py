import sys

# Plausible wrong solution: it counts subsequences by position
# (2^n - 1) instead of distinct strings, so repeated characters
# are overcounted.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = len(data[0])
    sys.stdout.write(str((pow(2, n, MOD) - 1) % MOD) + "\n")
