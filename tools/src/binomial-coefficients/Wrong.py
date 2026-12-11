import sys
# Plausible wrong solution: precompute factorials modulo MOD, but then
# "divide" them with ordinary integer division instead of multiplying
# by modular inverses. This breaks as soon as a factorial wraps mod MOD.
MOD = 1000000007
data = list(map(int, sys.stdin.buffer.read().split()))
if data:
    n = data[0]
    queries = [(data[1+2*i], data[2+2*i]) for i in range(n)]
    max_a = max(a for a, _ in queries)
    fact = [1] * (max_a + 1)
    for i in range(2, max_a + 1):
        fact[i] = fact[i-1] * i % MOD
    out = []
    for a, b in queries:
        out.append(str(fact[a] // fact[b] // fact[a-b]))
    sys.stdout.write("\n".join(out) + "\n")
