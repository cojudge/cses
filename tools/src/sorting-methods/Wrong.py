import sys

# Plausible wrong solution: it prints the inversion count for all
# four methods, ignoring that the other operations are stronger.
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]
    bit = [0] * (n + 2)

    def bit_sum(i):
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    answer = 0
    for idx, v in enumerate(xs):
        answer += idx - bit_sum(v)
        i = v
        while i < len(bit):
            bit[i] += 1
            i += i & -i
    sys.stdout.write(f"{answer} {answer} {answer} {answer}\n")
