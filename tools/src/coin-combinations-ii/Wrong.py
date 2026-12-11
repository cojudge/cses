MOD = 10**9 + 7
n, x = map(int, input().split())
c = list(map(int, input().split()))
dp = [0] * (x + 1)
dp[0] = 1
for s in range(1, x + 1):
    for coin in c:
        if coin <= s:
            dp[s] = (dp[s] + dp[s - coin]) % MOD
print(dp[x])
