import sys

# Plausible wrong solution: it assumes every rectangle whose area is
# at least k automatically contains all k letters.
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    answer = 0
    for h in range(1, n + 1):
        for w in range(1, n + 1):
            if h * w >= k:
                answer += (n - h + 1) * (n - w + 1)
    sys.stdout.write(str(answer) + "\n")
