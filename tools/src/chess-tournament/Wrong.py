import sys

# Plausible wrong solution: it ignores the requested degrees and just
# arranges the players in a cycle (or declares impossibility on odd sums).
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    x = [int(v) for v in data[1:1 + n]]
    if sum(x) % 2 == 1:
        sys.stdout.write("IMPOSSIBLE\n")
    else:
        games = [(i + 1, (i + 1) % n + 1) for i in range(n)] if n > 1 else []
        out = [str(len(games))] + [f"{u} {v}" for u, v in games]
        sys.stdout.write("\n".join(out) + "\n")
