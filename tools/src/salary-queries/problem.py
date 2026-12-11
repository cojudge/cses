DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A company has `n` employees, numbered `1, ..., n`, each with a salary. Process `q` operations:

- `! k x`: change employee `k`'s salary to `x`.
- `? a b`: count how many employees currently have a salary between `a` and `b`, inclusive.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `p[1], ..., p[n]`, the initial salaries.
- Then there are `q` lines, each starting with `!` or `?` followed by two integers as above.

**Output**

For every `?` operation, print the count on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ p[i], x ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ 10^9
'''

HINTS = ['Compress all salaries that ever occur (initial values and update targets), then a Fenwick tree over salary values maintains how many employees have each salary.', 'For a query [a, b], count compressed values up to b minus those below a, using binary search on the sorted distinct values.']

SAMPLES = [('5 3\n3 7 2 2 5\n? 2 3\n! 3 6\n? 2 3\n', '3\n2\n')]


def gen(rng):
    def case(n, q, hi):
        p = [rng.randint(1, hi) for _ in range(n)]
        lines = []
        for _ in range(q):
            if rng.random() < 0.5:
                lines.append(f'! {rng.randint(1, n)} {rng.randint(1, hi)}\n')
            else:
                a, b = sorted((rng.randint(1, hi), rng.randint(1, hi)))
                lines.append(f'? {a} {b}\n')
        return f'{n} {q}\n' + ' '.join(map(str, p)) + '\n' + ''.join(lines)
    return [
        '1 3\n5\n? 1 10\n! 1 1000000000\n? 1 10\n',
        '5 6\n10 10 10 10 10\n? 10 10\n! 3 9\n? 10 10\n? 9 9\n! 3 10\n? 10 10\n',
        '4 7\n1 1000000000 500000000 2\n? 1 1\n? 1000000000 1000000000\n? 1 1000000000\n? 2 999999999\n! 2 1\n? 1 1\n? 2 999999999\n',
        '3 5\n4 4 4\n! 1 7\n! 1 4\n! 1 7\n? 4 7\n? 5 6\n',
        case(10, 10, 10),
        case(1000, 1000, 100),
        case(200000, 200000, 100),
        '200000 200000\n' + ' '.join(['100'] * 200000) + '\n' + ('? 1 1000000000\n' * 200000),
    ]
