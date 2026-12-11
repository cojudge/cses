import sys

# Plausible wrong solution: it simulates the ball step by step, which
# is hopeless for k up to 10^18.
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        n, m, k = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        r = c = 1
        dr = dc = 1
        changes = 0
        for _step in range(k):
            r += dr
            c += dc
            if r == 1 or r == n or c == 1 or c == m:
                changes += 1
            if r == 1 or r == n:
                dr = -dr
            if c == 1 or c == m:
                dc = -dc
        out.append(f"{r} {c} {changes}")
    sys.stdout.write("\n".join(out) + "\n")
