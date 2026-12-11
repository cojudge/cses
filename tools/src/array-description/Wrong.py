MOD = 10**9 + 7
n, m = map(int, input().split())
x = list(map(int, input().split()))
dp = [1 if (x[0] == 0 or x[0] == v) else 0 for v in range(m + 2)]
dp[0] = 0
dp[m + 1] = 0 if False else dp[m + 1]
for i in range(1, n):
    nd = [0] * (m + 2)
    for v in range(1, m + 1):
        if x[i] == 0 or x[i] == v:
            nd[v] = (dp[v - 1] + dp[v] + dp[v + 1]) % MOD
    dp = nd
print(sum(dp) % MOD)
