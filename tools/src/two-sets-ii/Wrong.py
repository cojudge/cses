MOD = 10**9 + 7
n = int(input())
total = n * (n + 1) // 2
if total % 2:
    print(0)
else:
    half = total // 2
    dp = [0] * (half + 1)
    dp[0] = 1
    for v in range(1, n + 1):
        for s in range(half, v - 1, -1):
            dp[s] = (dp[s] + dp[s - v]) % MOD
    print(dp[half])  # counts ordered pairs
