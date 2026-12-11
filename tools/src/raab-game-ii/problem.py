DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Two players each have cards numbered `1, ..., n`. The game lasts `n` turns; on each turn both players play one remaining card, the player who played the higher card scores a point, and equal cards score nothing. Given `n` and the final scores `a` (first player) and `b` (second player), count the number of possible games (sequences of turns) with that outcome, modulo `1\\,000\\,000\\,007`.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the next `t` lines contains `n`, `a` and `b`.

**Output**

For each test case print the count modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ n ≤ 5000
- 0 ≤ a, b ≤ n
'''

HINTS = ['A game is a matching between the two players\' cards together with an ordering of the turns: n! times the number of permutations with a excedances, b deficiencies and n-a-b fixed points.', 'Count those permutations by inclusion-exclusion over fixed points from Eulerian numbers (by excedances), accumulated while building the Eulerian triangle row by row.']

SAMPLES = [('5\n3 1 2\n2 0 1\n5 2 2\n9 3 5\n4 4 1\n', '6\n0\n4200\n976757050\n0\n')]


def gen(rng):
    def pack(cases):
        return f"{len(cases)}\n" + "\n".join(f"{n} {a} {b}" for n, a, b in cases) + "\n"

    tests = [
        pack([(1, 0, 0), (1, 1, 0), (1, 0, 1)]),
        pack([(2, 0, 1), (2, 1, 0), (2, 1, 1), (2, 0, 0)]),
        pack([(3, 1, 2), (3, 2, 1), (3, 0, 0), (3, 3, 0)]),
        pack([(5, 2, 2), (5, 5, 0), (5, 0, 5), (5, 3, 3)]),
        pack([(3, 1, 2), (2, 0, 1), (5, 2, 2), (9, 3, 5), (4, 4, 1)]),
    ]
    cases = []
    for _ in range(100):
        n = rng.randint(1, 50)
        cases.append((n, rng.randint(0, n), rng.randint(0, n)))
    tests.append(pack(cases))
    # One maximum-size test: t = 1000 cases with n up to 5000.
    cases = []
    for _ in range(1000):
        n = rng.randint(1, 5000)
        cases.append((n, rng.randint(0, n), rng.randint(0, n)))
    tests.append(pack(cases))
    return tests
