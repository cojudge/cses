DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
An integer is given through its prime factorization: `n` distinct primes `x[1], ..., x[n]`, where prime `x[i]` appears with exponent `k[i]`. Find the number of divisors, the sum of the divisors, and the product of the divisors of this integer. Print each of the three values modulo `1\,000\,000\,007`.

**Input**

- The first line contains `n`, the number of parts in the factorization.
- After that, there are `n` lines. Each line contains integers `x` and `k`: a prime `x` and its exponent `k`.

**Output**

Print three integers modulo `1\,000\,000\,007`: the number of divisors, their sum, and their product.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 2 ≤ x ≤ 10^6
- each `x` is a distinct prime
- 1 ≤ k ≤ 10^9
'''

HINTS = ['For prod p^e the divisor count is prod(e+1) and the divisor sum is prod(1 + p + ... + p^e). For the product of all divisors, mind the parity of the divisor count: the exponent of p is e * D / 2, which must be reduced modulo 10^9+6 with care.']

SAMPLES = [('2\n2 2\n3 1\n', '6 28 1728\n')]


def gen(rng):
    tests = [
        '1\n2 1\n',
        '1\n2 1000000000\n',
        '1\n999983 1000000000\n',
        '3\n2 2\n3 4\n5 6\n',
        '3\n2 3\n3 2\n5 1\n',
        '4\n2 1\n3 1\n5 1\n7 1\n',
    ]

    # Primes up to 10^6 (bytearray sieve) for the larger tests.
    limit = 10**6
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = b'\x00' * ((limit - i * i) // i + 1)
    primes = [i for i in range(limit + 1) if sieve[i]]

    chosen = rng.sample(primes, 100)
    tests.append('100\n' + '\n'.join(
        f'{p} {rng.randint(1, 20)}' for p in chosen) + '\n')

    # One large test: 20000 sampled primes with large exponents.
    chosen = rng.sample(primes, 20000)
    tests.append(f'{len(chosen)}\n' + '\n'.join(
        f'{p} {rng.randint(1, 10**6)}' for p in chosen) + '\n')
    return tests
