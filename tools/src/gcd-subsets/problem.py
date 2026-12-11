DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, for every `k = 1, ..., n` count the non-empty subsets whose elements have greatest common divisor exactly `k`. Print the counts modulo `1,000,000,007`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print `n` integers: the number of non-empty subsets with gcd `1`, then `2`, and so on, modulo `1,000,000,007`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ n
'''

HINTS = ['For each d let F(d) be the number of non-empty subsets whose elements are all divisible by d; this is 2^(count of such elements) − 1. Recover the exact counts by subtracting over multiples from large d to small.']

SAMPLES = [('5\n5 4 4 2 3\n', '22 4 1 3 1\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make([5, 4, 4, 2, 3]),
        make([1]),
        make([2, 2, 2, 2]),
        make([1, 1, 1]),
        make(list(range(1, 51))),
        make([rng.randint(1, 1000) for _ in range(1000)]),
    ]
    # One maximum-size test.
    tests.append(make([rng.randint(1, 20000) for _ in range(20000)]))
    return tests
