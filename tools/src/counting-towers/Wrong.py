MOD = 10**9 + 7
t = int(input())
N = 10**6
wide = [0] * (N + 1)
split = [0] * (N + 1)
wide[1] = split[1] = 1
for i in range(1, N):
    wide[i + 1] = (2 * wide[i] + split[i]) % MOD
    split[i + 1] = (wide[i] + 3 * split[i]) % MOD
for _ in range(t):
    n = int(input())
    print((wide[n] + split[n]) % MOD)
