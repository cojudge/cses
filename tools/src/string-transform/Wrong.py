import sys

# Plausible wrong solution: it follows the LF-mapping in the forward
# direction instead of inverting it, traversing the rows the wrong way
# and producing a scrambled string.
data = sys.stdin.buffer.read().split()
if data:
    t = data[0].decode()
    n = len(t)
    codes = [0 if ch == '#' else ord(ch) - 96 for ch in t]
    counts = [0] * 27
    for c in codes:
        counts[c] += 1
    starts = [0] * 27
    running = 0
    for c in range(27):
        starts[c] = running
        running += counts[c]
    occ = starts[:]
    trans = [0] * n
    for i, c in enumerate(codes):
        trans[i] = occ[c]
        occ[c] += 1

    row = codes.index(0)
    out = []
    for _ in range(max(n - 1, 0)):
        row = trans[row]
        c = codes[row]
        out.append('#' if c == 0 else chr(c + 96))
    sys.stdout.write(''.join(out) + "\n")
