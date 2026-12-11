DIFFICULTY = 'Easy'
COMPARE = 'checker'

STATEMENT = '''
A labyrinth is drawn on an `n × m` grid. Each cell is floor (`.`), wall (`#`), the start (`A`) or the end (`B`); there is exactly one `A` and exactly one `B`. You may step to the cell directly above, below, left or right, but never into a wall or outside the grid.

Find a shortest path from `A` to `B`.

**Input**

- The first line contains `n` and `m`: the number of rows and columns.
- Then `n` lines follow, each with `m` characters from `.`, `#`, `A`, `B`.

**Output**

Print `YES` if `B` can be reached from `A`, otherwise print `NO`.

If it can be reached, also print the length of a shortest path and, on the next line, the path itself as a string of the characters `L` (left), `R` (right), `U` (up) and `D` (down). If there are several shortest paths, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 1000
'''

HINTS = ['Run a BFS from A. Store for every cell the direction you entered it from, then walk back from B to A to rebuild the path.']

SAMPLES = [('5 8\n########\n#.A#...#\n#.##.#B#\n#......#\n########\n', 'YES\n9\nLDDRRRRRU\n')]


def grid(rows):
    return f'{len(rows)} {len(rows[0])}\n' + '\n'.join(rows) + '\n'


def gen(rng):
    tests = [grid(['AB']), grid(['A#B']), grid(['A', 'B']), grid(['B..', '.#.', '..A'])]

    def rand(n, m, p):
        g = [['.' if rng.random() < p else '#' for _ in range(m)] for _ in range(n)]
        cells = rng.sample(range(n * m), 2)
        g[cells[0] // m][cells[0] % m] = 'A'
        g[cells[1] // m][cells[1] % m] = 'B'
        return grid([''.join(r) for r in g])
    tests += [rand(6, 7, 0.6), rand(30, 40, 0.65), rand(50, 50, 0.45), rand(300, 300, 0.7)]
    # B walled off completely
    g = [['.'] * 20 for _ in range(20)]
    g[0][0] = 'A'
    g[19][19] = 'B'
    g[18][19] = g[19][18] = '#'
    tests.append(grid([''.join(r) for r in g]))
    # maximum: serpentine corridor, the path visits about half the grid
    n = m = 1000
    rows = []
    for i in range(n):
        if i % 2 == 0:
            rows.append('.' * m)
        elif i % 4 == 1:
            rows.append('#' * (m - 1) + '.')
        else:
            rows.append('.' + '#' * (m - 1))
    rows[0] = 'A' + rows[0][1:]
    rows[-1] = rows[-1][:-1] + 'B'
    tests.append(grid(rows))
    return tests
