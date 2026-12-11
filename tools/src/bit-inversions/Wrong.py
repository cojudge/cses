import sys

# Plausible wrong solution: it only ever increases its recorded best
# run, using the run around the flipped bit, and never notices when a
# flip splits the previous longest run.
data = sys.stdin.buffer.read().split()
if data:
    bits = bytearray(data[0])
    n = len(bits)
    best = 1
    run = 1
    for i in range(1, n):
        run = run + 1 if bits[i] == bits[i - 1] else 1
        best = max(best, run)
    m = int(data[1])
    out = []
    for token in data[2:2 + m]:
        p = int(token) - 1
        bits[p] = 48 + (1 - (bits[p] - 48))
        length = 1
        q = p - 1
        while q >= 0 and bits[q] == bits[p]:
            length += 1
            q -= 1
        q = p + 1
        while q < n and bits[q] == bits[p]:
            length += 1
            q += 1
        best = max(best, length)
        out.append(str(best))
    sys.stdout.write(' '.join(out) + "\n")
