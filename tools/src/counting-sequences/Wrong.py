import sys

# Plausible wrong solution: it counts all k^n sequences, forgetting
# the requirement that every value appears at least once.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    sys.stdout.write(str(pow(k, n, MOD)) + "\n")
