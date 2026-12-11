import sys

# Plausible wrong solution: it counts all distinct rearrangements,
# ignoring the prohibition on equal adjacent characters.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    s = data[0].decode()
    n = len(s)
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    answer = fact[n]
    for ch in set(s):
        answer = answer * pow(fact[s.count(ch)], MOD - 2, MOD) % MOD
    sys.stdout.write(str(answer) + "\n")
