import sys

# Plausible wrong solution: it puts everyone on a single team, which
# is just one specific partition.
data = sys.stdin.buffer.read().split()
if data:
    n, x = int(data[0]), int(data[1])
    t = [int(v) for v in data[2:2 + n]]
    penalty = max(t) - min(t) if t else 0
    sys.stdout.write("1\n" if penalty <= x else "0\n")
