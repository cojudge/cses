DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
An `n × n` grid is given. Each cell is either empty (`.`) or contains a coin (`o`). In one move you choose a row or a column and remove all coins in it. Find the smallest possible number of moves after which no coins remain. If several optimal solutions exist, print any of them.

**Input**

- The first line contains `n`.
- Then there are `n` lines, each describing one row with `n` characters: `.` for an empty cell and `o` for a cell containing a coin.

**Output**

- First print `k`, the minimum number of moves.
- Then print `k` lines describing the moves. On each line print `1` followed by a row number, or `2` followed by a column number (rows and columns are numbered from `1`).

**Constraints:**

- 1 ≤ n ≤ 100
'''

HINTS = ['Model the grid as a bipartite graph between rows and columns, with an edge for every coin. The task is a minimum vertex cover, which by König\'s theorem has the same size as a maximum matching.']

SAMPLES = [('3\n..o\no.o\n...\n', '2\n1 2\n2 3\n')]


def gen(rng):
    def make(rows):
        return f"{len(rows)}\n" + '\n'.join(rows) + "\n"

    def random_grid(n, p):
        return [
            ''.join('o' if rng.random() < p else '.' for _ in range(n))
            for _ in range(n)
        ]

    tests = [
        make(['.']),
        make(['o']),
        make(['...', '...', '...']),
        make(['..o', 'o.o', '...']),
        make(['oooo', 'oooo', 'oooo', 'oooo']),
        make(random_grid(20, 0.3)),
        make(random_grid(50, 0.5)),
    ]
    # One maximum-size test.
    tests.append(make(random_grid(100, 0.4)))
    return tests
