import sys

# Plausible wrong solution: its transition window has width i+1
# instead of i (it allows the inserted number to create i new
# inversions), overcounting the permutations.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n, k = int(data[0]), int(data[1])
    dp = [0] * (k + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        pref = [0] * (k + 1)
        s = 0
        for j in range(k + 1):
            s = (s + dp[j]) % MOD
            pref[j] = s
        ndp = [0] * (k + 1)
        for j in range(k + 1):
            hi = pref[j]
            lo = j - i  # bug: should be j - (i - 1)
            ndp[j] = (hi - (pref[lo - 1] if lo > 0 else 0)) % MOD
        dp = ndp
    sys.stdout.write(str(dp[k] % MOD) + "\n")
