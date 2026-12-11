DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
An inversion in a permutation is a pair of positions `i < j` whose values are in the wrong order (`p[i] > p[j]`). Count the permutations of `1, ..., n` with exactly `k` inversions, modulo `1\\,000\\,000\\,007`.

**Input**

- The only input line contains `n` and `k`.

**Output**

Print the count modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ n ≤ 500
- 0 ≤ k ≤ n(n-1)/2
'''

HINTS = ['Insert the numbers one by one in increasing order: the new largest number can be placed to create any number from 0 to i-1 new inversions. Use prefix sums for the sliding-window transition.']

SAMPLES = [('4 3\n', '6\n')]


def gen(rng):
    tests = [
        '1 0\n',
        '2 0\n',
        '2 1\n',
        '4 3\n',
        '5 0\n',
        '5 10\n',
        '5 5\n',
        '10 20\n',
    ]
    for _ in range(3):
        n = rng.randint(20, 200)
        k = rng.randint(0, n * (n - 1) // 2)
        tests.append(f'{n} {k}\n')
    # One maximum-size test (the largest k needs the full DP table).
    tests.append('500 62375\n')
    return tests
