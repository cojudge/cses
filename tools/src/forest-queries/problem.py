DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
An `n × n` grid represents a forest. Each cell either is empty (`.`) or contains a tree (`*`). Rows and columns are numbered from `1`, with row `1` and column `1` at the upper-left corner. Answer `q` questions, each asking how many trees lie inside an axis-aligned rectangle given by its upper-left corner `(y1, x1)` and lower-right corner `(y2, x2)`.

**Input**

- The first line contains `n` and `q`.
- Then there are `n` lines of `n` characters each: `.` for an empty cell and `*` for a tree.
- Then there are `q` lines, each with four integers `y1 x1 y2 x2`.

**Output**

For each question, print the number of trees in the rectangle on its own line.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ q ≤ 2·10^5
- 1 ≤ y1 ≤ y2 ≤ n
- 1 ≤ x1 ≤ x2 ≤ n
'''

HINTS = ['Build a 2D prefix sum pref where pref[i][j] counts trees in the rectangle from (1,1) to (i,j).', 'The rectangle answer is pref[y2][x2] - pref[y1-1][x2] - pref[y2][x1-1] + pref[y1-1][x1-1].']

SAMPLES = [('4 3\n.*..\n*.**\n**..\n****\n2 2 3 4\n3 1 3 1\n1 1 2 2\n', '3\n1\n2\n')]


def gen(rng):
    def case(n, q, density):
        rows = []
        for _ in range(n):
            rows.append(''.join('*' if rng.random() < density else '.' for _ in range(n)))
        queries = []
        for _ in range(q):
            y1, y2 = sorted((rng.randint(1, n), rng.randint(1, n)))
            x1, x2 = sorted((rng.randint(1, n), rng.randint(1, n)))
            queries.append(f'{y1} {x1} {y2} {x2}\n')
        return f'{n} {q}\n' + '\n'.join(rows) + '\n' + ''.join(queries)
    return [
        '1 2\n*\n1 1 1 1\n1 1 1 1\n',
        '1 1\n.\n1 1 1 1\n',
        '3 4\n...\n...\n...\n1 1 3 3\n2 2 2 2\n1 1 1 3\n3 1 3 3\n',
        '3 4\n***\n***\n***\n1 1 3 3\n1 1 1 1\n2 2 3 3\n1 2 3 2\n',
        '4 5\n*.*.\n.*.*\n*.*.\n.*.*\n1 1 4 4\n1 1 1 1\n1 2 1 2\n2 1 3 2\n4 4 4 4\n',
        case(50, 200, 0.3),
        case(200, 15000, 0.5),
        '1000 200000\n' + ('.' * 1000 + '\n') * 1000 + ('1 1 1000 1000\n' * 200000),
    ]
