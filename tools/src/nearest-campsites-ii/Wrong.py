import sys

# Plausible wrong solution: it measures every free campsite's distance
# only to the first reserved campsite instead of the nearest one.
data = sys.stdin.buffer.read().split()
if data:
    n, m = int(data[0]), int(data[1])
    nums = list(map(int, data[2:]))
    reserved = [(nums[2 * i], nums[2 * i + 1]) for i in range(n)]
    free = [(nums[2 * n + 2 * i], nums[2 * n + 2 * i + 1]) for i in range(m)]
    rx, ry = reserved[0]
    answer = [abs(x - rx) + abs(y - ry) for x, y in free]
    sys.stdout.write(' '.join(map(str, answer)) + "\n")
