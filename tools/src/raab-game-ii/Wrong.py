import sys

# Plausible wrong solution: it only checks that a+b <= n and then
# counts every possible game, ignoring the exact scores a and b.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        n, a, b = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        if a + b > n:
            out.append("0")
        else:
            fact = 1
            for i in range(2, n + 1):
                fact = fact * i % MOD
            out.append(str(fact))
    sys.stdout.write("\n".join(out) + "\n")
