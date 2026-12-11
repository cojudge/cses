n = int(input())
dp = [0] * (n + 1)
dp[0] = 1
for s in range(1, n + 1):
    for d in range(1, 7):
        if s >= d:
            dp[s] += dp[s - d]
print(dp[n])
