import sys

# Plausible wrong solution: it counts only half the total deviation
# from one coin per cell, ignoring how far surplus coins must travel.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    cells = [int(x) for x in data[1:1 + 2 * n]]
    answer = sum(abs(c - 1) for c in cells) // 2
    sys.stdout.write(str(answer) + "\n")
