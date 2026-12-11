import sys

# Plausible wrong solution: it prints a single character, which is a
# subsequence whenever that letter occurs in the string.
data = sys.stdin.buffer.read().split()
if data:
    sys.stdout.write("A\n")
