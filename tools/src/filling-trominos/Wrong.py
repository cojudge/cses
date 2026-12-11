import sys

# Plausible wrong solution: it tiles with straight (I) trominoes laid
# horizontally instead of L-shaped ones.
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        n = int(data[idx]); m = int(data[idx + 1]); idx += 2
        if (n * m) % 3:
            out.append("NO")
        else:
            out.append("YES")
            row = ''.join(chr(ord('A') + (c % 3)) for c in range(m))
            out.extend([row] * n)
    sys.stdout.write("\n".join(out) + "\n")
