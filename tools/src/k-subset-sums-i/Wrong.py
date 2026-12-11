import sys
import heapq

# Plausible wrong solution: it generates subset sums of the absolute
# values and only afterwards fixes the sign by the total of the
# negatives, which misorders sums mixing signs.
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    xs = [int(v) for v in data[2:2 + n]]
    a = sorted(abs(v) for v in xs)
    out = [0]
    if a:
        h = [(a[0], 0)]
        while len(out) < k and h:
            s, i = heapq.heappop(h)
            out.append(s)
            if i + 1 < n:
                heapq.heappush(h, (s + a[i + 1], i + 1))
                heapq.heappush(h, (s - a[i] + a[i + 1], i + 1))
    neg_shift = sum(v for v in xs if v < 0)
    sys.stdout.write(' '.join(map(str, out[:k])) + "\n")
