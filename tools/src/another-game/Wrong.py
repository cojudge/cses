import sys

# Plausible wrong solution: ordinary Nim (xor of the heap sizes),
# ignoring that one move here touches a whole set of heaps at once.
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
