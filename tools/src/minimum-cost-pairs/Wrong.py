import sys

# Plausible wrong solution: it pairs neighbours greedily left to
# right (smallest adjacent gap first is not even attempted); here it
# simply pairs (0,1), (2,3), ... in sorted order for every k,
# prefixing the pairs, which is generally suboptimal.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    xs = sorted(int(v) for v in data[1:1 + n])
    gaps = [xs[i + 1] - xs[i] for i in range(0, n - 1, 2)]
    out = []
    total = 0
    for g in gaps:
        total += g
        out.append(str(total))
    sys.stdout.write(' '.join(out) + "\n")
