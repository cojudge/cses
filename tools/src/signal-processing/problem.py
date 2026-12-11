DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a signal `a` of length `n` and a mask `b` of length `m`. Move the mask through the signal from left to right, starting with only its last element overlapping the first signal element, then the last two, and so on, until it is fully overlapping, and continuing until only its first element overlaps the last signal element. At each mask position, compute the sum of products of aligned signal and mask values over the overlapping part.

**Input**

- The first line contains `n` and `m`: the lengths of the signal and the mask.
- The second line contains `n` integers `a1, ..., an`.
- The third line contains `m` integers `b1, ..., bm`.

**Output**

Print `n + m - 1` integers: the overlap sums at each mask position from left to right, separated by spaces.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ ai, bi ≤ 100
'''

HINTS = ['Sliding-mask sums are a convolution of the signal with the reversed mask.',
         'Coefficients can reach about 2 * 10^9, beyond one NTT modulus near 10^9, so combine convolutions under two NTT primes with CRT.']

SAMPLES = [('5 3\n1 3 2 1 4\n1 2 3\n', '3 11 13 10 16 9 4\n')]


def gen(rng):
    def fmt(a, b):
        return (f'{len(a)} {len(b)}\n'
                + ' '.join(map(str, a)) + '\n'
                + ' '.join(map(str, b)) + '\n')

    def random_values(count):
        return [rng.randint(1, 100) for _ in range(count)]

    return [
        fmt([100], [100]),
        fmt([7], [1, 2, 3, 4, 5]),
        fmt([1, 2, 3, 4, 5], [9]),
        fmt([100] * 1000, [100] * 1000),
        fmt(random_values(60000), random_values(60000)),
    ]
