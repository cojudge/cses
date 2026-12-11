import sys

# Plausible wrong solution: it assumes every subarray has distinct
# elements, so it counts the length of each subarray instead of the
# number of distinct values in it.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    answer = sum(length * (n - length + 1) for length in range(1, n + 1))
    sys.stdout.write(str(answer) + "\n")
