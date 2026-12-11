import sys
# Plausible wrong solution: treat every stair as a Nim heap and xor all
# pile sizes, ignoring that only even-numbered stairs matter.
data = sys.stdin.buffer.read().split()
if data:
    it = iter(data)
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        xorsum = 0
        for _ in range(n):
            xorsum ^= int(next(it))
        out.append("first" if xorsum != 0 else "second")
    sys.stdout.write("\n".join(out) + "\n")
