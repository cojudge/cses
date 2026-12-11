import sys

# Plausible wrong solution: it breaks the circle at a fixed point
# (flow across the last edge forced to zero) instead of optimising it.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    b = [int(x) for x in data[1 + n:1 + 2 * n]]
    running = 0
    answer = 0
    for i in range(n - 1):
        running += a[i] - b[i]
        answer += abs(running)
    sys.stdout.write(str(answer) + "\n")
