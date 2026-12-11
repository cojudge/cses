DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and `q` queries. For each query `[a, b]`, find the maximum sum of a contiguous subarray lying inside `x[a..b]`. The empty subarray (sum 0) is allowed, so the answer is never negative.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the answer.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- -10^9 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Use a segment tree with (sum, best prefix, best suffix, best subarray) in every node.',
         'For a query, merge the O(log n) nodes covering [a, b] in left-to-right order.']

SAMPLES = [('8 4\n2 5 1 -2 3 -1 -7 1\n2 4\n2 5\n6 7\n4 8\n', '6\n7\n0\n3\n')]


def case(rng, n, q, lo, hi, wide=False):
    x = [rng.randint(lo, hi) for _ in range(n)]
    lines = []
    for _ in range(q):
        if wide:
            a = rng.randint(1, 10)
            b = rng.randint(n - 10, n)
        else:
            a = rng.randint(1, n)
            b = rng.randint(a, n)
        lines.append(f'{a} {b}')
    return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 1\n-5\n1 1\n', case(rng, 6, 10, -10, -1), case(rng, 10, 30, -10, 10),
            case(rng, 300, 1000, -100, 100), case(rng, 2000, 2000, -5, 5),
            '3 1\n1000000000 1000000000 1000000000\n1 3\n',
            case(rng, 1000, 1000, 999999000, 10**9, wide=True),     # answers near 2·10^13
            case(rng, 6000, 6000, -10, 10),
            '200000 200000\n' + ' '.join(['1'] * 200000) + '\n' + ('1 200000\n' * 200000)]
