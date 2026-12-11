## Approach

By Burnside's lemma, the number of distinct necklaces is the average number of colourings fixed by each of the `n` rotations. Rotating by `i` positions splits the pearls into `gcd(i, n)` cycles, and a colouring is fixed exactly when every cycle is single-coloured, giving `m^gcd(i, n)` fixed colourings. Grouping the rotations by `d = n / gcd(i, n)` (there are `φ(d)` of each), the sum is `Σ_{d | n} φ(d) · m^{n/d}`. Divide by `n` with the modular inverse `n^(p−2)`, since `10^9+7` is prime and larger than `n`. Plain integer division of the reduced sum is wrong.

## Complexity Analysis

- **Time Complexity:** O(n log log n) for the totient sieve, plus O(√n log n) for the divisor sum
- **Space Complexity:** O(n)

## Implementation

```python
import sys

MOD = 10**9 + 7


def main():
    n, m = map(int, sys.stdin.buffer.read().split())
    # Burnside: rotation by i fixes m^gcd(i, n) colourings. Exactly phi(d) rotations
    # have gcd(i, n) = n / d, so sum over divisors d of n: phi(d) * m^(n / d).
    phi = list(range(n + 1))
    for p in range(2, n + 1):
        if phi[p] == p:  # p is prime
            for multiple in range(p, n + 1, p):
                phi[multiple] -= phi[multiple] // p
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += phi[d] * pow(m, n // d, MOD)
            if d != n // d:
                total += phi[n // d] * pow(m, d, MOD)
        d += 1
    answer = total % MOD * pow(n, MOD - 2, MOD) % MOD  # divide by n via Fermat inverse
    sys.stdout.write(f'{answer}\n')


main()
```
