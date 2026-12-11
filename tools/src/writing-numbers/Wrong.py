import sys

# Plausible wrong solution: it assumes the binding constraint is the
# total number of digit presses (10n) spread evenly, i.e. about 10n
# single-digit numbers can simply be written.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    sys.stdout.write(str(10 * n) + "\n")
