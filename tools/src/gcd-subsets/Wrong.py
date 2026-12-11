import sys

# Plausible wrong solution: for each k it counts only the subsets
# formed from elements exactly equal to k, ignoring subsets whose
# elements are larger multiples of k but still have gcd k.
MOD = 1_000_000_007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    values = [int(v) for v in data[1:1 + n]]
    freq = [0] * (n + 1)
    for v in values:
        if v <= n:
            freq[v] += 1
    pow2 = [1] * (n + 1)
    for i in range(1, n + 1):
        pow2[i] = (pow2[i - 1] * 2) % MOD
    out = [str(pow2[freq[k]] - 1) for k in range(1, n + 1)]
    sys.stdout.write(' '.join(out) + "\n")
