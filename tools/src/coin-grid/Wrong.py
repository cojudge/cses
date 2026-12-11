import sys

# Plausible wrong solution: it clears every row. This always empties
# the grid but is usually far from the minimum number of moves.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    out = [str(n)]
    for i in range(1, n + 1):
        out.append(f"1 {i}")
    sys.stdout.write("\n".join(out) + "\n")
