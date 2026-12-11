import sys
# Plausible wrong solution: off-by-one indexing, computing F[n+1]
# (with F[0]=0, F[1]=1) instead of F[n] via fast doubling.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0]) + 1
    a, b = 0, 1
    for bit in bin(n)[2:]:
        c = a * ((2 * b - a) % MOD) % MOD
        d = (a * a + b * b) % MOD
        if bit == "0":
            a, b = c, d
        else:
            a, b = d, (c + d) % MOD
    sys.stdout.write(str(a) + "\n")
