## Approach

A solution always exists. Let `a` be the identity, so we need a permutation `b` with `i + b[i]` prime for every `i`. Let `top = n` and let `p` be the smallest prime greater than `top`. By Bertrand's postulate `p ≤ 2·top`, so the range `p − top .. top` is non-empty, and setting `b[i] = p − i` maps it onto itself with every sum equal to `p`. The numbers `1 .. p − top − 1` are still unused; they form a smaller instance, so repeat with `top = p − top − 1` until nothing is left. For `n = 1` this gives `1 + 1 = 2`. A sieve up to `2n` provides the primes.

## Complexity Analysis

- **Time Complexity:** O(n log log n) for the sieve, O(n) for the construction
- **Space Complexity:** O(n)

## Implementation

```python
import sys


def main():
    n = int(sys.stdin.buffer.read().split()[0])

    # sieve of Eratosthenes up to 2n + 1
    limit = 2 * n + 1
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))

    partner = [0] * (n + 1)
    top = n
    while top > 0:
        prime = top + 1
        while not is_prime[prime]:
            prime += 1                  # Bertrand: prime <= 2 * top
        for i in range(prime - top, top + 1):
            partner[i] = prime - i      # i + partner[i] == prime
        top = prime - top - 1           # numbers 1..top are still unpaired

    first = ' '.join(map(str, range(1, n + 1)))
    second = ' '.join(map(str, partner[1:]))
    sys.stdout.write(first + '\n' + second + '\n')


main()
```
