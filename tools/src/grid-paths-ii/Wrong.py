import sys

# Plausible wrong solution: it counts all monotone paths and ignores
# the traps entirely.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    fact = [1] * (2 * n + 1)
    for i in range(1, 2 * n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (2 * n + 1)
    if n:
        inv_fact[2 * n] = pow(fact[2 * n], MOD - 2, MOD)
        for i in range(2 * n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD
    answer = fact[2 * n - 2] * inv_fact[n - 1] % MOD * inv_fact[n - 1] % MOD if n >= 1 else 1
    sys.stdout.write(str(answer) + "\n")
