## Approach

Replace each number by the parity vector of its prime exponents over GF(2) (primes up to 5000, via a smallest-prime-factor sieve). A subset's product is a perfect square exactly when the xor (sum over GF(2)) of its parity vectors is the zero vector. The subsets summing to zero are the kernel of the linear map given by the vectors, an affine subspace of dimension `n - rank`, so there are exactly `2^(n - rank)` of them including the empty subset. Gaussian elimination on the parity masks (stored as Python-integer bitsets, or `BitSet`s in Java) computes the rank.

## Complexity Analysis

- **Time Complexity:** O(n · (log x + rank)) for factorisation and elimination, easily fast for n = 5000
- **Space Complexity:** O(n · primes / wordsize) for the basis, in practice O(primes^2 / wordsize)

## Implementation

```python
import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]

    limit = max(2, max(xs) if xs else 2)
    spf = list(range(limit + 1))
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    prime_index = {}
    for v in range(2, limit + 1):
        if spf[v] == v:
            prime_index[v] = len(prime_index)

    def parity_mask(x):
        # Bitmask over primes <= 5000 of primes with odd exponent in x.
        mask = 0
        while x > 1:
            p = spf[x]
            odd = 0
            while x % p == 0:
                x //= p
                odd ^= 1
            if odd:
                mask |= 1 << prime_index[p]
        return mask

    # A subset product is a square iff the xor of the parity masks is
    # zero. The subsets summing to zero form a linear subspace of
    # dimension n - rank over GF(2), so there are 2^(n - rank) of them
    # (the empty subset included). Gaussian elimination on the masks
    # with Python integers as bitsets finds the rank.
    basis = {}
    rank = 0
    for x in xs:
        v = parity_mask(x)
        while v:
            b = v.bit_length() - 1
            if b in basis:
                v ^= basis[b]
            else:
                basis[b] = v
                rank += 1
                break

    sys.stdout.write(str(pow(2, n - rank, MOD)) + "\n")


main()
```
