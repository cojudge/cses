import sys

# Plausible wrong solution: it guesses the outcome from the parity of n.
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    for i in range(t):
        n = int(data[1 + i])
        out.append("first" if n % 2 == 0 else "second")
    sys.stdout.write("\n".join(out) + "\n")
