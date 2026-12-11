DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, consider the sums of all subsets with exactly `m` elements. Find the `k` smallest such sums and print them in increasing order.

**Input**

- The first line contains `n`, `m`, and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print `k` integers: the `k` smallest subset sums (of exactly `m` elements) in increasing order.

**Constraints:**

- 1 ≤ m < n ≤ 2·10^5
- 1 ≤ k ≤ min(C(n, m), 2·10^5)
- −10^9 ≤ x[i] ≤ 10^9
'''

HINTS = ['Sort the array. A subset is described by its m positions; start from the first m and repeatedly increment positions, always the leftmost possible to move first. A heap over (sum, position changed, new index, limit) generates sums in order.']

SAMPLES = [('5 3 9\n-3 1 5 2 0\n', '-2 -1 0 2 3 3 4 6 7\n')]


def gen(rng):
    def make(n, m, k, xs):
        return f"{n} {m} {k}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make(5, 3, 9, [-3, 1, 5, 2, 0]),
        make(4, 2, 6, [1, 2, 3, 4]),
        make(6, 3, 20, [-2, -1, 0, 1, 2, 3]),
        make(100, 50, 1000, [rng.randint(-100, 100) for _ in range(100)]),
        make(2000, 1000, 10000, [rng.randint(-10 ** 9, 10 ** 9) for _ in range(2000)]),
    ]
    # One large test.
    tests.append(make(15000, 7500, 15000, [rng.randint(-10 ** 9, 10 ** 9) for _ in range(15000)]))
    return tests
