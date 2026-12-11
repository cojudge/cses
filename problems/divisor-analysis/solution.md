## Approach

For `N = prod p_i^e_i` the divisor count is `D = prod (e_i + 1)`, and the divisor sum factors as `prod (1 + p_i + ... + p_i^e_i)`, each geometric sum evaluated modulo `1_000_000_007` as `(p_i^(e_i+1) - 1) / (p_i - 1)` using a Fermat inverse of `p_i - 1`. In the product of all divisors, `p_i` appears with exponent `e_i * D / 2`. Every `p_i` is coprime to the modulus, so that exponent may be reduced modulo `10^9 + 6`; the halving must be done on an actually even factor, using `D` modulo `2 * (10^9 + 6)` when `D` is even, or halving each `e_i` (all even) when `D` is odd.

## Complexity Analysis

- **Time Complexity:** O(n log MOD) for n modular exponentiations
- **Space Complexity:** O(n) to store the factorization

## Implementation

```python
import sys

MOD = 1_000_000_007
PHI = MOD - 1  # exponent modulus for Fermat reduction (base coprime to MOD)


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    values = iter(data)
    n = int(next(values))
    factors = [(int(next(values)), int(next(values))) for _ in range(n)]

    count_mod = 1        # D mod MOD, D = total number of divisors
    d_mod_phi = 1        # D mod (MOD - 1)
    d_mod_two_phi = 1    # D mod 2*(MOD - 1), so D/2 can be taken mod (MOD - 1)
    any_odd_exponent = False
    sum_mod = 1
    for prime, exponent in factors:
        ep1 = exponent + 1
        count_mod = count_mod * ep1 % MOD
        d_mod_phi = d_mod_phi * ep1 % PHI
        d_mod_two_phi = d_mod_two_phi * ep1 % (2 * PHI)
        if exponent % 2 == 1:
            any_odd_exponent = True
        # Geometric sum 1 + prime + ... + prime^exponent, via the
        # closed form (p^(e+1) - 1) / (p - 1) with Fermat inverses.
        term = (pow(prime, ep1, MOD) - 1) * pow(prime - 1, MOD - 2, MOD) % MOD
        sum_mod = sum_mod * term % MOD

    # Product of all divisors: prime^exponent occurs in the total product
    # with exponent exponent * D / 2. Since the prime is coprime to MOD,
    # that exponent only matters modulo MOD - 1. The division by two is
    # done on whichever factor is even: D itself when D is even, or every
    # exponent (all even then) when D is odd.
    product_mod = 1
    if any_odd_exponent:
        half_d = d_mod_two_phi // 2
        for prime, exponent in factors:
            exponent_mod = (exponent % PHI) * half_d % PHI
            product_mod = product_mod * pow(prime, exponent_mod, MOD) % MOD
    else:
        for prime, exponent in factors:
            exponent_mod = (exponent // 2 % PHI) * d_mod_phi % PHI
            product_mod = product_mod * pow(prime, exponent_mod, MOD) % MOD

    sys.stdout.write(f"{count_mod} {sum_mod} {product_mod}\n")


main()
```
