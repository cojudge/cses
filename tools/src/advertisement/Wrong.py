import sys

# Plausible wrong solution: it assumes the tallest board's height can
# be used across the whole fence width.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    heights = [int(x) for x in data[1:1 + n]]
    sys.stdout.write(str(max(heights) * n if heights else 0) + "\n")
