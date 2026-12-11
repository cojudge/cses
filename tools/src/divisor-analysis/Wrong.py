import sys

# Plausible wrong solution: count and sum are correct, but the product
# of the divisors is mistaken for the number itself, prod p^e.
MOD = 1000000007
PHI = MOD - 1
data = sys.stdin.buffer.read().split()
if data:
    values = iter(data)
    n = int(next(values))
    factors = [(int(next(values)), int(next(values))) for _ in range(n)]
    count_mod = 1
    sum_mod = 1
    number_mod = 1
    for prime, exponent in factors:
        count_mod = count_mod * (exponent + 1) % MOD
        term = (pow(prime, exponent + 1, MOD) - 1) * pow(prime - 1, MOD - 2, MOD) % MOD
        sum_mod = sum_mod * term % MOD
        number_mod = number_mod * pow(prime, exponent % PHI, MOD) % MOD
    sys.stdout.write(f"{count_mod} {sum_mod} {number_mod}\n")
