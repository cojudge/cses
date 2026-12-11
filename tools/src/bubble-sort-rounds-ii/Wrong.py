import sys

# Plausible wrong solution: it simulates the rounds literally, but
# stops after the first round regardless of k (and cannot handle
# large k efficiently).
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    xs = [int(v) for v in data[2:2 + n]]
    if k > 0:
        for i in range(n - 1):
            if xs[i] > xs[i + 1]:
                xs[i], xs[i + 1] = xs[i + 1], xs[i]
    sys.stdout.write(' '.join(map(str, xs)) + "\n")
