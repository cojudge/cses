import sys

# Plausible wrong solution: it assumes the cell value depends only on
# the nearer border, answering min(y, x) - 1.
data = sys.stdin.buffer.read().split()
if len(data) >= 2:
    y, x = int(data[0]), int(data[1])
    sys.stdout.write(str(min(y, x) - 1) + "\n")
