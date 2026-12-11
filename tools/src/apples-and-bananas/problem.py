DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` apples and `m` bananas, and every fruit has an integer weight between `1` and `k`. For each combined weight `w` from `2` to `2k`, count how many ways there are to choose one apple and one banana whose weights sum to `w`. Fruits of equal weight are still distinct choices: if there are `x` apples and `y` bananas of suitable weights, they contribute `x * y` ways.

**Input**

- The first line contains `k`, `n` and `m`.
- The second line contains `n` integers: the apple weights.
- The third line contains `m` integers: the banana weights.

**Output**

Print `2k - 1` integers: for each `w = 2, ..., 2k` in order, the number of pairs with combined weight `w`, separated by spaces.

**Constraints:**

- 1 ≤ k, n, m ≤ 2·10^5
- 1 ≤ ai, bi ≤ k
'''

HINTS = ['Build frequency arrays for the apple weights and the banana weights; the answer array is their convolution.',
         'Pair counts can reach about 4 * 10^10, beyond one NTT modulus near 10^9, so combine two NTT primes with CRT.']

SAMPLES = [('5 3 4\n5 2 5\n4 3 2 3\n', '0 0 1 2 1 2 4 2 0\n')]


def gen(rng):
    def fmt(k, apples, bananas):
        return (f'{k} {len(apples)} {len(bananas)}\n'
                + ' '.join(map(str, apples)) + '\n'
                + ' '.join(map(str, bananas)) + '\n')

    def random_values(count, k):
        return [rng.randint(1, k) for _ in range(count)]

    return [
        fmt(1, [1], [1]),
        fmt(10, [1] * 1000, [1] * 1000),
        fmt(100, random_values(1000, 100), random_values(1000, 100)),
        fmt(10000, random_values(10000, 10000), random_values(10000, 10000)),
        fmt(200000, [200000] * 200000, [200000] * 200000),
    ]
