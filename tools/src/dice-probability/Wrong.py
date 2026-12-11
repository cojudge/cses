import sys

# Plausible wrong solution: it counts only the outcomes whose sum is
# exactly b, instead of every sum from a to b.
data = sys.stdin.buffer.read().split()
if data:
    n, a, b = (int(x) for x in data[:3])
    dp = [0] * (6 * n + 1)
    dp[0] = 1
    for _ in range(n):
        ndp = [0] * (6 * n + 1)
        for s, c in enumerate(dp):
            if c:
                for d in range(1, 7):
                    ndp[s + d] += c
        dp = ndp
    prob = dp[b] / 6 ** n
    sys.stdout.write(f"{prob:.6f}\n")
