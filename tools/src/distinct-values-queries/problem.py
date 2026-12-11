DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers. Answer `q` queries: how many distinct values occur in the subarray `x[a..b]`?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the number of distinct values in the range.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Count each value at the position of its first occurrence inside the range: position i counts if the previous occurrence of x[i] is before a.',
         'Process queries offline sorted by one endpoint and maintain a Fenwick tree over positions.']

SAMPLES = [('5 3\n3 2 3 1 2\n1 3\n2 4\n1 5\n', '2\n3\n3\n')]


def fmt(x, lines):
    return f"{len(x)} {len(lines)}\n" + " ".join(map(str, x)) + "\n" + "\n".join(lines) + "\n"


def ranges(rng, n, q):
    out = []
    for _ in range(q):
        a = rng.randint(1, n)
        out.append(f"{a} {rng.randint(a, n)}")
    return out


def gen(rng):
    tests = ['1 1\n7\n1 1\n', fmt([5] * 6, ranges(rng, 6, 8))]
    for n, q, v in ((10, 30, 4), (1000, 1000, 100), (2000, 1500, 50), (2000, 2000, 100)):
        tests.append(fmt([rng.randint(1, v) for _ in range(n)], ranges(rng, n, q)))
    n = 20000
    tests.append(fmt([rng.randint(1, 100) for _ in range(n)], [f'1 {n}'] * n))
    return tests
