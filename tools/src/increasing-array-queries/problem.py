DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers. In one operation you may increase any single element by one.

Answer `q` queries: considering only the subarray `x[a..b]`, what is the minimum number of operations that makes it non-decreasing (every element at least as large as the one before it)?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the minimum number of operations.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Each element must be raised to the maximum of the elements before it in the range, so the answer is (sum of prefix maxima from a to b) − (sum of x[a..b]).',
         'From a, the prefix maximum stays x[a] until the next strictly larger element. Sweep a from right to left with a monotonic stack of these blocks and keep cumulative block sums.']

SAMPLES = [('5 3\n2 10 4 2 5\n3 5\n2 2\n1 4\n', '2\n0\n14\n')]


def fmt(x, lines):
    return f"{len(x)} {len(lines)}\n" + " ".join(map(str, x)) + "\n" + "\n".join(lines) + "\n"


def ranges(rng, n, q):
    out = []
    for _ in range(q):
        a = rng.randint(1, n)
        out.append(f"{a} {rng.randint(a, n)}")
    return out


def gen(rng):
    tests = ['1 1\n5\n1 1\n', fmt([5, 4, 3, 2, 1], ranges(rng, 5, 10)), fmt([3, 3, 3], ranges(rng, 3, 5))]
    for n, q, v in ((10, 30, 10), (1000, 1000, 100), (2000, 1500, 30), (2000, 2000, 100)):
        tests.append(fmt([rng.randint(1, v) for _ in range(n)], ranges(rng, n, q)))
    # first element huge, the rest small: answers near 2·10^14
    n = 6000
    x = [10**9] + [rng.randint(1, 100) for _ in range(n - 1)]
    qs = ranges(rng, n, n - 500) + [f"1 {rng.randint(n - 500, n)}" for _ in range(500)]
    tests.append(fmt([1] * 200000, ['1 200000'] * 200000))
    rng.shuffle(qs)
    tests.append(fmt(x, qs))
    return tests
