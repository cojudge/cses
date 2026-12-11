import sys

# Plausible wrong solution: greedy by pages-per-price, and it ignores
# how many copies of each book actually exist.
data = sys.stdin.buffer.read().split()
if data:
    n, x = int(data[0]), int(data[1])
    h = [int(v) for v in data[2:2 + n]]
    s = [int(v) for v in data[2 + n:2 + 2 * n]]
    order = sorted(range(n), key=lambda i: s[i] / h[i], reverse=True)
    pages = 0
    for i in order:
        take = x // h[i]
        pages += take * s[i]
        x -= take * h[i]
    sys.stdout.write(str(pages) + "\n")
