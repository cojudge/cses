import sys

# Plausible wrong solution: it uses ceil(max(x, y) / 2) from the
# 1-based coordinates, ignoring both the parity adjustment and the
# exceptional cells next to the corner.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        x, y = int(data[idx]), int(data[idx + 1])
        idx += 2
        out.append(str((max(x, y) + 1) // 2))
    sys.stdout.write("\n".join(out) + "\n")
