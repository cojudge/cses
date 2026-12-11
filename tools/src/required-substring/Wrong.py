import sys

# Naive attempt: on a mismatch the automaton always resets to state 0,
# ignoring border fallbacks of the pattern prefix.
MOD = 1_000_000_007
lines = sys.stdin.buffer.read().split()
n = int(lines[0])
pattern = lines[1].decode()
m = len(pattern)

dp = [0] * m
dp[0] = 1
for _ in range(n):
    ndp = [0] * m
    for state in range(m):
        if dp[state] == 0:
            continue
        for c in range(26):
            ns = state + 1 if chr(65 + c) == pattern[state] else 0
            if ns < m:
                ndp[ns] = (ndp[ns] + dp[state]) % MOD
    dp = ndp

avoid = sum(dp) % MOD
total = pow(26, n, MOD)
sys.stdout.write(str((total - avoid) % MOD) + '\n')
