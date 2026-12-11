DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Let `p(n, k)` be the `k`-th permutation of `1, 2, ..., n` in lexicographic order. For example, `p(4, 1) = [1, 2, 3, 4]` and `p(4, 2) = [1, 2, 4, 3]`.

Answer `t` tests of two kinds:

- `1 n k`: print `p(n, k)`;
- `2 n p1 p2 ... pn`: the permutation `p(n, k)` is given; print `k`.

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains a test in one of the formats above.

**Output**

For each test print the answer: a permutation as `n` space-separated numbers, or the number `k`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ n ≤ 20
- 1 ≤ k ≤ n!
'''

HINTS = ['The first element of p(n, k) is determined by which block of (n−1)! permutations k falls into.',
         'Use 0-based ranks: rank = Σ (number of smaller unused values) · (remaining length − 1)!. Note that 20! fits in a signed 64-bit integer.']

SAMPLES = [('6\n1 4 1\n1 4 2\n2 4 1 2 3 4\n2 4 1 2 4 3\n1 5 42\n2 5 2 4 5 3 1\n',
            '1 2 3 4\n1 2 4 3\n1\n2\n2 4 5 3 1\n42\n')]

from math import factorial


def gen(rng):
    tests = []
    lines = ['1 1 1', '2 1 1', f'1 20 {factorial(20)}', '2 20 ' + ' '.join(map(str, range(20, 0, -1))),
             '1 20 1', '2 20 ' + ' '.join(map(str, range(1, 21)))]
    tests.append(f'{len(lines)}\n' + '\n'.join(lines) + '\n')
    lines = []
    for _ in range(1000):
        n = rng.randint(1, 20)
        if rng.random() < 0.5:
            lines.append(f'1 {n} {rng.randint(1, factorial(n))}')
        else:
            p = list(range(1, n + 1))
            rng.shuffle(p)
            lines.append(f'2 {n} ' + ' '.join(map(str, p)))
    tests.append(f'{len(lines)}\n' + '\n'.join(lines) + '\n')
    lines = [f'1 20 {rng.randint(factorial(20) - 10**6, factorial(20))}' for _ in range(500)]
    lines += ['2 20 ' + ' '.join(map(str, rng.sample(range(1, 21), 20))) for _ in range(500)]
    tests.append(f'{len(lines)}\n' + '\n'.join(lines) + '\n')
    lines = [f'1 3 {k}' for k in range(1, 7)] + [f'2 3 {a} {b} {c}' for a, b, c in
             ((1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1))]
    tests.append(f'{len(lines)}\n' + '\n'.join(lines) + '\n')
    return tests

