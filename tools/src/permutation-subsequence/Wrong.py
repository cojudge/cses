import sys

# Plausible wrong solution: it prints the values common to both
# arrays in increasing numeric order, which need not be a subsequence
# of either array (and need not be longest).
data = sys.stdin.buffer.read().split()
if data:
    n, m = int(data[0]), int(data[1])
    a = [int(v) for v in data[2:2 + n]]
    b = [int(v) for v in data[2 + n:2 + n + m]]
    common = sorted(set(a) & set(b))
    sys.stdout.write(str(len(common)) + "\n" + ' '.join(map(str, common)) + "\n")
