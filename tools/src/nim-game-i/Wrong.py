import sys
# Plausible wrong solution: parity of the total number of sticks decides,
# instead of the xor of the heap sizes.
data = sys.stdin.buffer.read().split()
if data:
    it = iter(data)
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        total = 0
        for _ in range(n):
            total += int(next(it))
        out.append("first" if total % 2 == 1 else "second")
    sys.stdout.write("\n".join(out) + "\n")
