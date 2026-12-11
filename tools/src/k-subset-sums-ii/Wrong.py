import sys

# Plausible wrong solution: it only moves the last chosen element
# rightwards (keeping the other m-1 elements fixed at the smallest
# ones), missing most subsets.
data = sys.stdin.buffer.read().split()
if data:
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    xs = sorted(int(v) for v in data[3:3 + n])
    base = sum(xs[:m])
    out = []
    for i in range(m, n):
        out.append(base - xs[m - 1] + xs[i])
        if len(out) >= k - 1:
            break
    out = [base] + out
    sys.stdout.write(' '.join(map(str, out[:k])) + "\n")
