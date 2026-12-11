import sys

# Plausible wrong solution: ordinary Nim (xor of the full heap sizes),
# forgetting that a move here may remove only 1, 2, or 3 sticks.
data = sys.stdin.buffer.read().split()
if data:
    values = iter(data)
    t = int(next(values))
    out = []
    for _ in range(t):
        n = int(next(values))
        xorsum = 0
        for _ in range(n):
            xorsum ^= int(next(values))
        out.append("first" if xorsum != 0 else "second")
    sys.stdout.write("\n".join(out) + "\n")
