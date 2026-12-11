DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, consider the sums of all `2^n` subsets (including the empty subset with sum `0`). Find the `k` smallest subset sums and print them in increasing order.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print `k` integers: the `k` smallest subset sums in increasing order.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k ≤ min(2^n, 2·10^5)
- −10^9 ≤ x[i] ≤ 10^9
'''

HINTS = ['Separate negative and positive elements: a subset sum is a sum of chosen negatives plus the negatives total offset. For the positive part, generate subset sums in order with a heap: from a sum, the next ones add the next unused element or swap the last taken one.']

SAMPLES = [('4 9\n1 6 3 -3\n', '-3 -2 0 0 1 1 3 3 4\n')]


def gen(rng):
    def make(n, k, xs):
        return f"{n} {k}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make(4, 9, [1, 6, 3, -3]),
        make(1, 2, [-5]),
        make(5, 10, [1, 1, 1, 1, 1]),
        make(6, 20, [-3, -1, 2, 4, -2, 5]),
        make(100, 1000, [rng.randint(-100, 100) for _ in range(100)]),
        make(2000, 10000, [rng.randint(-10 ** 9, 10 ** 9) for _ in range(2000)]),
    ]
    # One large test.
    tests.append(make(15000, 15000, [rng.randint(-10 ** 9, 10 ** 9) for _ in range(15000)]))
    return tests
