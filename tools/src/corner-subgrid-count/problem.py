DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an `n` by `n` grid whose cells are black (`1`) or white (`0`). A subgrid is called *beautiful* if its height and width are both at least 2 and all four of its corners are black.

Count how many beautiful subgrids there are.

**Input**

- The first line contains `n`, the size of the grid.
- Each of the next `n` lines contains a string of `n` characters `0` and `1`.

**Output**

Print the number of beautiful subgrids.

**Constraints:**

- 1 ≤ n ≤ 3000
'''

HINTS = ['Fix the top and bottom rows of the subgrid: any two columns that are black in both rows form a beautiful subgrid.',
         'Represent each row as a bitset; AND-ing a row pair and counting set bits c contributes c choose 2 subgrids.']

SAMPLES = [('5\n00010\n11111\n00110\n11001\n00010\n', '4\n')]


def gen(rng):
    def fmt(rows):
        return f'{len(rows)}\n' + '\n'.join(rows) + '\n'

    def random_grid(n, p_one):
        return [''.join('1' if rng.random() < p_one else '0' for _ in range(n)) for _ in range(n)]

    return [
        fmt(['0']),
        fmt(['11', '11']),
        fmt(['1001', '0000', '0000', '1001']),
        fmt(['101', '010', '101']),
        fmt(random_grid(50, 0.5)),
        fmt(random_grid(300, 0.3)),
        fmt(['1' * 3000 for _ in range(3000)]),
    ]
