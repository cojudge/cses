DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, consider pairings of `k` disjoint pairs (each element in at most one pair); the cost of a pair `(a, b)` is `|a − b|`. For every `k = 1, ..., ⌊n/2⌋`, print the minimum total cost of a pairing with exactly `k` pairs.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print `⌊n/2⌋` integers: the minimum costs for `k = 1, 2, ..., ⌊n/2⌋`.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Sort first: optimal pairs are neighbours in sorted order. The best-cost functions for intervals are concave in the number of pairs, so two halves combine by merging sorted marginal gains (plus the crossing pair option).']

SAMPLES = [('8\n3 1 2 7 9 3 4 7\n', '0 0 1 6\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    small = [3, 1, 2, 7, 9, 3, 4, 7]
    tests = [
        make(small),
        make([5, 5]),
        make([1, 2, 3, 4]),
        make([10, 1, 10, 1, 10, 1]),
        make([rng.randint(1, 100) for _ in range(50)]),
        make([rng.randint(1, 10 ** 9) for _ in range(2000)]),
    ]
    # One maximum-size test.
    tests.append(make([rng.randint(1, 1000) for _ in range(120000)]))
    return tests
