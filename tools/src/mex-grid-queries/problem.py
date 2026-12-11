DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Consider an infinite two-dimensional grid whose rows and columns are numbered from `1`. The number in each cell is the smallest nonnegative integer that appears neither to the left of the cell in its row nor above the cell in its column. Given the coordinates `(y, x)` of a cell, print the number in that cell.

**Input**

- The only line contains two integers `y` and `x`.

**Output**

- Print the value in the cell `(y, x)`.

**Constraints:**

- 1 ≤ y, x ≤ 10^9
'''

HINTS = ['Write the coordinates starting from 0. The grid has a simple closed form in terms of bitwise XOR of the zero-based coordinates.']

SAMPLES = [('3 5\n', '6\n')]


def gen(rng):
    def make(y, x):
        return f"{y} {x}\n"

    tests = [
        make(1, 1),
        make(3, 5),
        make(1, 10 ** 9),
        make(10 ** 9, 1),
        make(10 ** 9, 10 ** 9),
        make(1, 2),
        make(2, 1),
    ]
    tests.append(make(rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)))
    return tests


def solve(inp):
    data = inp.split()
    if len(data) < 2:
        return ''
    y, x = int(data[0]), int(data[1])
    return f"{(y - 1) ^ (x - 1)}\n"
