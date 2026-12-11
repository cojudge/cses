DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array `x` of `n` integers. Answer `q` queries: given `a`, `b`, `c` and `d`, how many positions `i` satisfy `a ≤ i ≤ b` and `c ≤ x[i] ≤ d`?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains four integers `a`, `b`, `c`, `d`.

**Output**

For each query, print the count.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
- 1 ≤ c ≤ d ≤ 10^9
'''

HINTS = ['Write the answer as F(b) − F(a−1), where F(p) counts positions i ≤ p with c ≤ x[i] ≤ d.',
         'Answer all F values offline: sweep p from left to right, inserting x[p] into a Fenwick tree over compressed values.']

SAMPLES = [('8 4\n3 2 4 5 1 1 5 3\n2 4 2 4\n5 6 2 9\n1 8 1 5\n3 3 4 4\n', '2\n0\n8\n1\n')]


def fmt(x, lines):
    return f"{len(x)} {len(lines)}\n" + " ".join(map(str, x)) + "\n" + "\n".join(lines) + "\n"


def ranges(rng, n, q):
    out = []
    for _ in range(q):
        a = rng.randint(1, n)
        out.append(f"{a} {rng.randint(a, n)}")
    return out


def queries(rng, n, q, vmax):
    out = []
    for r in ranges(rng, n, q):
        c = rng.randint(1, vmax)
        out.append(f"{r} {c} {rng.randint(c, vmax)}")
    return out


def gen(rng):
    tests = ['1 3\n5\n1 1 5 5\n1 1 1 4\n1 1 6 1000000000\n']
    for n, q, v in ((10, 30, 10), (1000, 1000, 100), (2000, 1500, 30), (2000, 2000, 100)):
        tests.append(fmt([rng.randint(1, v) for _ in range(n)], queries(rng, n, q, v)))
    n = 6000
    tests.append(fmt([5] * 200000, ['1 200000 1 10'] * 200000))
    tests.append(fmt([rng.randint(1, 1000) for _ in range(n)], queries(rng, n, n, 100)))
    return tests
