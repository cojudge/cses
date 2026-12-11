DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a binary string of length `n`. For every distance `k` from `1` to `n - 1`, count the pairs of positions `(i, j)` with `i - j = k` such that both positions contain `1`. Positions are counted with the larger index first, so each unordered pair of `1`s at distance `k` contributes exactly one to the answer for that `k`.

**Input**

- The only input line contains a binary string of length `n` consisting of characters `0` and `1`.

**Output**

Print `n - 1` integers: for every distance `k = 1, ..., n - 1` in order, the number of pairs at that distance.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
'''

HINTS = ['The answer for distance k is a correlation sum over the string, which a single convolution computes for all k at once.',
         'Convolve the string with its reversal under a suitable NTT prime; counts stay below the modulus so results are exact.']

SAMPLES = [('1001011010\n', '1 2 3 0 2 1 0 1 0\n')]


def gen(rng):
    def random_string(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    sparse = ['0'] * 200000
    for pos in range(0, 200000, 1000):
        sparse[pos] = '1'

    return [
        '0' * 10 + '\n',
        '1' * 10 + '\n',
        '0000010000\n',
        '1010101010\n',
        random_string(1000, '01'),
        random_string(20000, '01'),
        ''.join(sparse) + '\n',
    ]
