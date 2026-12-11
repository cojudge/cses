DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A building plan is drawn on an `n × m` grid. Every cell is either floor (`.`) or wall (`#`). From a floor cell you can step to the floor cell directly above, below, left or right of it.

A room is a maximal group of floor cells that can all reach each other. Count the rooms.

**Input**

- The first line contains `n` and `m`: the number of rows and columns.
- Then `n` lines follow, each with `m` characters `.` or `#`.

**Output**

The number of rooms.

**Constraints:**

- 1 ≤ n, m ≤ 1000
'''

HINTS = ['Each room is a connected component of floor cells. Start a BFS/DFS from every floor cell that has not been visited yet and count how many times you start one.']

SAMPLES = [('5 8\n########\n#..#...#\n####.#.#\n#..#...#\n########\n', '3\n')]


def grid(rows):
    return f'{len(rows)} {len(rows[0])}\n' + '\n'.join(rows) + '\n'


def gen(rng):
    tests = [grid(['.']), grid(['#']), grid(['.#.#.']), grid(['.', '#', '.', '.'])]

    def rand(n, m, p):
        return grid([''.join('.' if rng.random() < p else '#' for _ in range(m)) for _ in range(n)])
    tests.append(rand(8, 9, 0.5))
    tests.append(rand(60, 70, 0.6))
    # checkerboard: every floor cell is its own room
    tests.append(grid([''.join('.' if (i + j) % 2 == 0 else '#' for j in range(150)) for i in range(150)]))
    # serpentine corridor: one long room (bad for recursive DFS)
    n = m = 1000
    rows = []
    for i in range(n):
        if i % 2 == 0:
            rows.append('.' * m)
        elif i % 4 == 1:
            rows.append('#' * (m - 1) + '.')
        else:
            rows.append('.' + '#' * (m - 1))
    tests.append(grid(rows))
    tests.append(rand(200, 200, 0.55))
    return tests
