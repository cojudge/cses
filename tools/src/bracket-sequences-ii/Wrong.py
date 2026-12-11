import sys

# Plausible wrong solution: it ignores the balance left by the prefix and
# counts the suffix as if it were a fresh balanced sequence of length r.
MOD = 1_000_000_007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    prefix = data[1].decode() if len(data) > 1 else ""
    r = n - len(prefix)
    if r % 2:
        print(0)
    else:
        k = r // 2
        ans = 1
        # Catalan number C_r / (k+1) with small factorials via math.comb
        from math import comb
        print(comb(r, k) // (k + 1) % MOD)
