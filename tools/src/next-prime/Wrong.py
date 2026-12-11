import sys

# Plausible wrong solution: assume any integer coprime to 30 must be
# prime (seive out only 2, 3, 5), missing composites such as 49 or 121.
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    for tok in data[1:t + 1]:
        candidate = int(tok) + 1
        while candidate % 2 == 0 or candidate % 3 == 0 or candidate % 5 == 0:
            candidate += 1
        out.append(str(candidate))
    sys.stdout.write("\n".join(out) + "\n")
