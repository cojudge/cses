## Approach

Gauss's Eureka theorem says every positive integer is a sum of three triangle numbers, so the answer is 1, 2 or 3. `n` is a triangle number iff `8n + 1` is a perfect square. For two terms, `T(a) + T(b) = n` rearranges to `(a + b + 1)² + (a − b)² = 4n + 1`. Conversely, any way of writing `4n + 1` as a sum of two squares (one odd, one even) gives valid `a ≥ b ≥ 0`, and when `n` is not itself triangular both parts are positive. By the sum of two squares theorem, `4n + 1` is such a sum iff every prime `≡ 3 (mod 4)` divides it to an even power. Trial division by primes up to `√(4·10^12 + 1) ≈ 2·10^6` settles it. Otherwise the answer is 3. (Directly trying every triangle number below `n` also works in a compiled language, about `1.4·10^6` checks per test.)

## Complexity Analysis

- **Time Complexity:** O(√N / log N) per test after an O(√N) sieve, with N = 4·10^12
- **Space Complexity:** O(√N)

## Implementation

```python
import sys
from math import isqrt


def is_triangle(n):
    """n = k(k+1)/2 for some k >= 1  <=>  8n + 1 is a perfect square."""
    s = isqrt(8 * n + 1)
    return s * s == 8 * n + 1


def primes_up_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b'\0\0'
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(limit + 1) if sieve[i]]


PRIMES = primes_up_to(2 * 10**6 + 10)  # sqrt(4·10^12 + 1) is about 2·10^6


def sum_of_two_squares(v):
    """Fermat/Euler: v is a sum of two squares iff primes 3 (mod 4) occur to even powers."""
    for p in PRIMES:
        if p * p > v:
            break
        if v % p == 0:
            exponent = 0
            while v % p == 0:
                v //= p
                exponent += 1
            if p % 4 == 3 and exponent % 2 == 1:
                return False
    return v % 4 != 3  # the remaining v is 1 or a prime


def main():
    data = sys.stdin.buffer.read().split()
    out = []
    for token in data[1:1 + int(data[0])]:
        n = int(token)
        if is_triangle(n):
            out.append(1)
        elif sum_of_two_squares(4 * n + 1):
            # T(a) + T(b) = n  <=>  (a + b + 1)^2 + (a - b)^2 = 4n + 1, and n is not a single
            # triangle number, so both parts are positive.
            out.append(2)
        else:
            out.append(3)  # Gauss: every number is a sum of three triangle numbers
    sys.stdout.write('\n'.join(map(str, out)) + '\n')


main()
```
