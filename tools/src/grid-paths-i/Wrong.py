n = int(input())
g = [input() for _ in range(n)]
dp = [[0] * n for _ in range(n)]
dp[0][0] = 1
for i in range(n):
    for j in range(n):
        if g[i][j] == '*':
            dp[i][j] = 0
        elif i or j:
            dp[i][j] = (dp[i - 1][j] if i else 0) + (dp[i][j - 1] if j else 0)
print(dp[n - 1][n - 1])
