DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a set of `n` positive integers, choose two disjoint non-empty subsets with the same sum. Print both subsets; any valid pair is accepted.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- For the first subset print its size on one line, then its elements on the next line. Then do the same for the second subset. If several solutions exist, print any of them. If no solution exists, print `IMPOSSIBLE`.

**Constraints:**

- 3 ≤ n ≤ 40
- sum of all x[i] ≤ 2^n − 2
'''

HINTS = ['Under the sum constraint two distinct subsets share a sum by pigeonhole. Build subset sums incrementally with a hash map and extract the disjoint parts from a collision; for large values use signed (+1/0/−1) assignments on two halves and look for matching sums.']

SAMPLES = [('6\n1 2 3 5 7 8\n', '2\n2 3\n1\n5\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    def bounded(xs):
        # Enforce sum <= 2^n - 2 by clamping the largest element.
        n = len(xs)
        limit = (1 << n) - 2
        total = sum(xs)
        if total > limit:
            excess = total - limit
            i = max(range(n), key=lambda j: xs[j])
            xs[i] -= excess
            if xs[i] < 1:
                xs[i] = 1
        return xs

    tests = [
        make([1, 2, 3, 5, 7, 8]),
        make([5, 5, 5]),
        make([1, 1, 1, 1]),
        make(bounded([rng.randint(1, 20) for _ in range(10)])),
        make(bounded([rng.randint(1, 100) for _ in range(40)])),
        # Powers of two with adjusted last element (sum = 2^40 - 2).
        make([1 << i for i in range(39)] + [(1 << 39) - 2]),
    ]
    # One maximum-size test.
    tests.append(make(bounded([rng.randint(1, 10 ** 6) for _ in range(40)])))
    return tests
