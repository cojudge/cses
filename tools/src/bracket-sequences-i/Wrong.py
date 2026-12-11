import sys
# Plausible wrong solution: C(n, n/2) sequences with equally many opening
# and closing brackets, forgetting the prefix condition (the division
# by k+1 in the Catalan formula).
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    if n % 2:
        sys.stdout.write("0\n")
    else:
        k = n // 2
        def fact_mod(v):
            r = 1
            for i in range(2, v + 1):
                r = r * i % MOD
            return r
        ans = fact_mod(n) * pow(fact_mod(k), MOD - 2, MOD) % MOD
        ans = ans * pow(fact_mod(k), MOD - 2, MOD) % MOD
        sys.stdout.write(str(ans) + "\n")
