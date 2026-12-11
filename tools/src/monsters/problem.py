DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are in a labyrinth on an `n × m` grid together with some monsters. Each cell is floor (`.`), wall (`#`), your start (`A`) or a monster (`M`); there is exactly one `A`. Every time you take a step up, down, left or right, each monster may simultaneously take a step too (or stay). Nobody can enter walls or leave the grid.

You want to reach any cell on the border of the grid without ever being in the same cell as a monster. Your plan must succeed no matter how the monsters move, even if they know your whole route in advance.

**Input**

- The first line contains `n` and `m`.
- Then `n` lines follow, each with `m` characters from `.`, `#`, `A`, `M`.

**Output**

Print `YES` if you can escape, otherwise `NO`.

If you can escape, also print the length of your route and, on the next line, the route as a string of `L`, `R`, `U`, `D`. The route may have any length up to `n·m`. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 1000
'''

HINTS = ['Run a multi-source BFS from all monsters to get the earliest time a monster can be in each cell.',
         'Then BFS from A, only entering a cell if you arrive strictly before any monster could.']

SAMPLES = [('5 8\n########\n#M..A..#\n#.#.M#.#\n#M#..#..\n#.######\n', 'YES\n5\nRRDDR\n')]


def grid(rows):
    return f'{len(rows)} {len(rows[0])}\n' + '\n'.join(rows) + '\n'


def gen(rng):
    tests = [grid(['A']), grid(['###', '#A#', '###']), grid(['#.#', '#A#', '#M#']),
             grid(['#####', '#A..M', '#####']),            # monster blocks the only exit
             grid(['#####', '#...#', '#.A..', '#M###'])]   # race to the exit

    def rand(n, m, p, monsters):
        g = [['.' if rng.random() < p else '#' for _ in range(m)] for _ in range(n)]
        cells = rng.sample(range(n * m), monsters + 1)
        for c in cells[1:]:
            g[c // m][c % m] = 'M'
        # put A in the interior when possible
        a = (n // 2) * m + m // 2
        if a in cells[1:]:
            a = cells[0]
        g[a // m][a % m] = 'A'
        return grid([''.join(r) for r in g])
    tests += [rand(8, 8, 0.7, 2), rand(30, 30, 0.7, 5), rand(100, 120, 0.75, 20), rand(300, 300, 0.8, 50)]
    # maximum: open room, A in the centre, monsters near some exits
    n = m = 1000
    g = [['.'] * m for _ in range(n)]
    g[500][500] = 'A'
    for _ in range(300):
        r, c = rng.randrange(n), rng.randrange(m)
        if abs(r - 500) + abs(c - 500) > 450 and min(r, c, n - 1 - r, m - 1 - c) > 30:
            g[r][c] = 'M'
    for i in range(n):
        if i != 500:
            g[i][700] = '#' if g[i][700] != 'M' else 'M'
    tests.append(grid([''.join(r) for r in g]))
    return tests
