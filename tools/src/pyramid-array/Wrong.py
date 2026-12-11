import sys

# Plausible wrong solution: it counts the inversions needed to sort
# the array in increasing order, instead of allowing a pyramid shape
# that decreases after a peak.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]
    values = sorted(set(xs))
    rank = {v: i + 1 for i, v in enumerate(values)}
    bit = [0] * (n + 2)

    def bit_sum(i):
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    answer = 0
    for idx, v in enumerate(xs):
        r = rank[v]
        answer += idx - bit_sum(r)  # previous elements greater than v
        i = r
        while i <= n:
            bit[i] += 1
            i += i & -i
    sys.stdout.write(str(answer) + "\n")
