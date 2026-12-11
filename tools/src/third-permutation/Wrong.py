import sys

# Plausible wrong solution: it simply prints b, forgetting that c must
# also differ from b in every position.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    b = data[1 + n:1 + 2 * n]
    sys.stdout.write(' '.join(x.decode() for x in b) + "\n")
