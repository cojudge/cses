DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a binary string of length `n`, for every `k = 0, ..., n` count the non-empty substrings that contain exactly `k` ones.

**Input**

- The only line contains a binary string of length `n`.

**Output**

- Print `n + 1` integers: the numbers of substrings containing exactly `0, 1, ..., n` ones, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
'''

HINTS = ['Look at the gaps of zeros before, between, and after the ones. For k ≥ 1 the answer is a correlation sum over this gap sequence, which a convolution produces for all k at once.']

SAMPLES = [('101\n', '1 4 1 0\n')]


def gen(rng):
    def make(bits):
        return bits + "\n"

    def random_bits(length):
        return ''.join(rng.choice('01') for _ in range(length))

    tests = [
        make('0'),
        make('1'),
        make('00000'),
        make('11111'),
        make('10' * 500),
        make(('0' * 500 + '1') * 10),
        make(random_bits(1000)),
    ]
    # One maximum-size test.
    tests.append(make(random_bits(120000)))
    return tests
