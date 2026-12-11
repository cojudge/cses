import sys

# Plausible wrong solution: it only ever increases elements (like the
# version where decreasing is not allowed), greedily raising each
# element to match its predecessor when needed.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]
    cost = 0
    for i in range(1, n):
        if xs[i] < xs[i - 1]:
            cost += xs[i - 1] - xs[i]
            xs[i] = xs[i - 1]
    sys.stdout.write(str(cost) + "\n")
