DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
An `n × n` grid has some squares that contain traps. You start in the upper-left square and want to reach the lower-right square, moving only **right** or **down** one square at a time and never stepping on a trap. Count the possible paths modulo 10^9+7.

**Input**

- The first line contains `n`.
- The next `n` lines each contain `n` characters: `.` for a free square and `*` for a trap.

**Output**

The number of paths modulo 10^9+7. If a trap is on the start or the end square, the answer is 0.

**Constraints:**

- 1 ≤ n ≤ 1000
'''

HINTS = ['paths[r][c] = paths[r-1][c] + paths[r][c-1] for a free square, and 0 for a trap.']

SAMPLES = [('4\n....\n.*..\n...*\n*...\n', '3\n')]


def gen(rng):
    def grid(n, p):
        rows = [''.join('*' if rng.random() < p else '.' for _ in range(n)) for _ in range(n)]
        return rows

    def fmt(rows):
        return f'{len(rows)}\n' + '\n'.join(rows) + '\n'

    tests = ['1\n.\n', '1\n*\n', '2\n*.\n..\n', '2\n..\n.*\n', '2\n.*\n*.\n']
    r = grid(8, 0.15); r[0] = '.' + r[0][1:]; r[-1] = r[-1][:-1] + '.'
    tests.append(fmt(r))
    r = grid(300, 0.02); r[0] = '.' + r[0][1:]; r[-1] = r[-1][:-1] + '.'
    tests.append(fmt(r))
    r = grid(1000, 0.0)
    tests.append(fmt(r))
    r = grid(1000, 0.001); r[0] = '.' + r[0][1:]; r[-1] = r[-1][:-1] + '.'
    tests.append(fmt(r))
    r = grid(1000, 0.0); r[500] = '*' * 1000
    tests.append(fmt(r))
    return tests
