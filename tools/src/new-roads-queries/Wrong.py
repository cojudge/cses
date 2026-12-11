import sys

# Naive attempt: only a direct road between the queried cities counts,
# ignoring routes through intermediate cities.
data = list(map(int, sys.stdin.buffer.read().split()))
n, m, q = data[0], data[1], data[2]
first_day = {}
pos = 3
for day in range(1, m + 1):
    a, b = data[pos], data[pos + 1]
    pos += 2
    key = (min(a, b), max(a, b))
    if key not in first_day:
        first_day[key] = day
out = []
for _ in range(q):
    a, b = data[pos], data[pos + 1]
    pos += 2
    out.append(str(first_day.get((min(a, b), max(a, b)), -1)))
sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
