DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers. Process `q` queries of two kinds:

- `1 k u`: set the value at position `k` to `u`;
- `2 a b`: report the maximum prefix sum of the subarray `x[a..b]`, that is, the largest value of `x[a] + x[a+1] + ... + x[j]` over `a − 1 ≤ j ≤ b`. The empty prefix (sum 0) counts, so the answer is never negative.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains a query `1 k u` or `2 a b`.

**Output**

For each query of the second kind, print the answer.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- -10^9 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Build a segment tree where each node stores the sum of its range and the best prefix sum of its range.',
         'Combining a left part L and right part R: sum = L.sum + R.sum, prefix = max(L.prefix, L.sum + R.prefix).']

SAMPLES = [('8 4\n1 2 -1 3 1 -5 1 4\n2 2 6\n1 4 -2\n2 2 6\n2 3 4\n', '5\n2\n0\n')]


def case(rng, n, q, lo, hi, upd=0.4):
    x = [rng.randint(lo, hi) for _ in range(n)]
    lines = []
    for _ in range(q):
        if rng.random() < upd:
            lines.append(f'1 {rng.randint(1, n)} {rng.randint(lo, hi)}')
        else:
            a = rng.randint(1, n)
            lines.append(f'2 {a} {rng.randint(a, n)}')
    return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 3\n-5\n2 1 1\n1 1 7\n2 1 1\n',
            case(rng, 5, 10, -10, -1), case(rng, 10, 30, -10, 10), case(rng, 300, 1000, -100, 100),
            case(rng, 2000, 2000, -5, 5), case(rng, 2000, 2000, -100, 100, upd=0.5),
            case(rng, 6000, 6000, -10, 10),
            '200000 200000\n' + ' '.join(['1'] * 200000) + '\n' + ('2 1 200000\n' * 100000) + ('1 1 -1\n2 1 200000\n' * 50000)]
