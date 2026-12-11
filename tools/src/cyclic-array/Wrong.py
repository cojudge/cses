import sys

# Plausible wrong solution: it greedily cuts the linear array from
# position 1 only, never considering that an optimal division may
# start at a different point of the cycle.
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    x = [int(v) for v in data[2:2 + n]]
    cnt = 0
    i = 0
    while i < n:
        total = 0
        while i < n and total + x[i] <= k:
            total += x[i]
            i += 1
        cnt += 1
    sys.stdout.write(str(cnt) + "\n")
