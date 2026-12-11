DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an integer `n` and `k` distinct prime numbers `a[1], ..., a[k]`. Count how many integers in the range `1, 2, ..., n` are divisible by at least one of these primes.

**Input**

- The first line contains integers `n` and `k`.
- The second line contains `k` prime numbers `a[1], ..., a[k]`.

**Output**

Print the number of integers between `1` and `n` that are divisible by at least one of the given primes.

**Constraints:**

- 1 ≤ n ≤ 10^18
- 1 ≤ k ≤ 20
- 2 ≤ a[i] ≤ n
'''

HINTS = ['Use inclusion-exclusion over subsets of the primes. Prune any subset whose product already exceeds n before multiplying further.']

SAMPLES = [('20 2\n2 5\n', '12\n')]


def gen(rng):
    first_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
                    31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    tests = [
        '2 1\n2\n',
        '3 1\n3\n',
        '10 3\n2 3 5\n',
        '100 4\n2 3 5 7\n',
        '1000000 6\n2 3 5 7 11 13\n',
        '1000000000000000000 1\n2\n',
        '1000000000000000000 3\n998244353 999999937 1000000007\n',
    ]
    chosen = rng.sample(first_primes, rng.randint(1, 10))
    tests.append(f'{rng.randint(10**12, 10**18)} {len(chosen)}\n'
                 + ' '.join(map(str, chosen)) + '\n')
    # One maximum-size test: k = 20 with the smallest primes, which keeps
    # the most subset products within n = 10^18.
    tests.append('1000000000000000000 20\n' + ' '.join(map(str, first_primes)) + '\n')
    return tests
