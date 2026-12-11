DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Fill an `n x m` grid with L-trominoes: pieces covering exactly three squares in an L shape (three squares of some `2 x 2` block). Every square must be covered by exactly one tromino. In the output, squares belonging to the same tromino must have the same letter, and squares belonging to different trominoes must have different letters whenever they are adjacent (so the trominoes are exactly the connected components of equal letters). If there are several answers, print any of them.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the next `t` lines contains `n` and `m`.

**Output**

For each test case print `YES` if a tiling exists, otherwise `NO`. If the answer is `YES`, also print `n` lines of `m` letters `A`–`Z` describing the tiling.

**Constraints:**

- 1 ≤ t ≤ 100
- 1 ≤ n, m ≤ 100
'''

HINTS = ['A 2x3 (or 3x2) block is tiled by two L-trominoes. The remaining both-odd cases reduce to a few special blocks such as 9x5, 9x7 and 9x9.', 'Necessary conditions: the area is divisible by 3, neither side is 1, and the rectangle is not 3 by odd (or odd by 3).']

SAMPLES = [('2\n4 6\n4 7\n', 'YES\nAADDBB\nACCDEB\nBCAEEC\nBBAACC\nNO\n')]


def gen(rng):
    def pack(sizes):
        return f"{len(sizes)}\n" + "\n".join(f"{n} {m}" for n, m in sizes) + "\n"

    tests = [
        pack([(4, 6), (4, 7)]),
        pack([(1, 3), (3, 3), (3, 5), (5, 3)]),
        pack([(2, 3), (3, 2), (3, 4), (4, 3), (2, 9), (9, 2)]),
        pack([(5, 9), (9, 5), (9, 7), (7, 9), (9, 9), (3, 9)]),
        pack([(15, 5), (15, 7), (13, 15), (11, 9), (9, 11), (5, 21)]),
        pack([(1, 1), (1, 100), (100, 1), (2, 2), (5, 5), (100, 100)]),
    ]
    sizes = [(rng.randint(1, 100), rng.randint(1, 100)) for _ in range(100)]
    tests.append(pack(sizes))
    # One maximum-size test: t = 100 large tileable grids.
    big = [(99, 99), (100, 99), (99, 100), (98, 99), (99, 98), (96, 99)]
    tests.append(pack([big[i % len(big)] for i in range(100)]))
    return tests
