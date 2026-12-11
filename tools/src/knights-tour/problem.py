DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
A knight stands on an `8 × 8` chessboard. Find a sequence of knight moves that visits every square exactly once, starting from the given square. A knight moves two squares in one direction (horizontally or vertically) and one square in the perpendicular direction.

**Input**

The only line contains `x` and `y`: the column and the row of the starting square (columns are numbered from left to right, rows from top to bottom, both starting at 1).

**Output**

Print an `8 × 8` grid of the numbers `1, 2, ..., 64`: the number in row `r`, column `c` tells on which move the knight is on that square (`1` is the starting square). If there are several answers, print any of them.

**Constraints:**

- 1 ≤ x, y ≤ 8
'''

HINTS = ["Warnsdorff's rule: always move to the square with the fewest onward moves.",
         'Add backtracking for the rare cases where the greedy choice gets stuck; it almost never has to undo anything.']

SAMPLES = [('2 1\n', '8 1 10 13 6 3 20 17\n11 14 7 2 19 16 23 4\n26 9 12 15 24 5 18 21\n49 58 25 28 51 22 33 30\n40 27 50 59 32 29 52 35\n57 48 41 44 37 34 31 62\n42 39 46 55 60 63 36 53\n47 56 43 38 45 54 61 64\n')]


def gen(rng):
    starts = [(1, 1), (8, 8), (1, 8), (8, 1), (4, 5), (3, 7), (7, 2), (5, 4), (2, 6), (6, 3)]
    return [f'{x} {y}\n' for x, y in starts]
