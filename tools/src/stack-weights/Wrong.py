import sys

# Plausible wrong solution: it decides the heavier stack by counting
# coins, ignoring that one heavy coin can outweigh several light ones.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    left = right = 0
    out = []
    idx = 1
    for _ in range(n):
        c = int(data[idx]); s = int(data[idx + 1]); idx += 2
        if s == 1:
            left += 1
        else:
            right += 1
        out.append('>' if left > right else '<' if right > left else '?')
    sys.stdout.write("\n".join(out) + "\n")
