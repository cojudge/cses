DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a cyclic array of `n` values (positions `n` and `1` are neighbours). Divide the cycle into contiguous subarrays (arcs) covering every element exactly once, so that the sum of each subarray is at most `k`. Every individual value is at most `k`, so a division always exists. What is the minimum possible number of subarrays?

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the minimum number of subarrays.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ k ≤ 10^18
'''

HINTS = ['Duplicate the array and, with prefix sums and two pointers, compute for each start the farthest reachable end within sum k. Binary lifting then counts greedy segments from every possible start fast.']

SAMPLES = [('8 5\n2 2 2 1 3 1 2 1\n', '3\n')]


def gen(rng):
    def make(n, k, xs):
        return f"{n} {k}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make(1, 5, [5]),
        make(2, 4, [3, 4]),
        make(8, 5, [2, 2, 2, 1, 3, 1, 2, 1]),
        make(10, 3, [1] * 10),
        make(6, 10, [5, 5, 5, 5, 5, 5]),
        make(7, 100, [10, 20, 30, 40, 1, 2, 3]),
    ]
    for _ in range(2):
        n = rng.randint(50, 2000)
        xs = [rng.randint(1, 10 ** 9) for _ in range(n)]
        k = rng.randint(max(xs), 10 ** 12)
        tests.append(make(n, k, xs))
    # One large test.
    n = 60000
    xs = [rng.randint(1, 1000) for _ in range(n)]
    tests.append(make(n, 5000, xs))
    return tests
