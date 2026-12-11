import sys

# Plausible wrong solution: the Fenwick prefix includes equal values,
# so it counts non-decreasing subsequences instead of strictly
# increasing ones.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    x = [int(v) for v in data[1:1 + n]]
    values = sorted(set(x))
    comp = {v: i + 1 for i, v in enumerate(values)}
    size = len(values) + 2
    bit = [0] * size

    def bit_sum(i):
        s = 0
        while i > 0:
            s = (s + bit[i]) % MOD
            i -= i & -i
        return s

    def bit_add(i, delta):
        while i < size:
            bit[i] = (bit[i] + delta) % MOD
            i += i & -i

    total = 0
    for v in x:
        c = comp[v]
        cur = (1 + bit_sum(c)) % MOD  # bug: includes equal values
        bit_add(c, cur)
        total = (total + cur) % MOD
    sys.stdout.write(str(total) + "\n")
