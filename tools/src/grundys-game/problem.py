DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There is a heap of `n` coins and two players who move alternately. On each move, a player chooses a heap and splits it into two nonempty heaps with different numbers of coins. The player who makes the last move wins. Both players play optimally. For each given heap size, decide whether the first player wins.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the next `t` lines contains one integer `n`, the starting heap size.

**Output**

For each test case print `first` if the first player wins, otherwise print `second`.

**Constraints:**

- 1 ≤ t ≤ 10^5
- 1 ≤ n ≤ 10^6
'''

HINTS = ['A heap of size 1 or 2 cannot be split, so it is losing. This is an impartial splitting game, so heap sizes have Sprague-Grundy values.']

SAMPLES = [('3\n6\n7\n8\n', 'first\nsecond\nfirst\n')]

LOSING = [1, 2, 4, 7, 10, 20, 23, 26, 50, 53, 270, 273, 276, 282, 285, 288,
          316, 334, 337, 340, 346, 359, 362, 365, 386, 389, 392, 566, 630, 633,
          636, 639, 673, 676, 682, 685, 923, 926, 929, 932, 1222]


def gen(rng):
    tests = [
        '1\n1\n',
        '5\n1\n2\n4\n7\n10\n',
        '5\n3\n5\n6\n8\n9\n',
    ]
    # Every losing heap size in range, plus their neighbours.
    values = []
    for x in LOSING:
        values.extend([x - 1, x, x + 1])
    values = [v for v in values if 1 <= v <= 1000000]
    tests.append(f'{len(values)}\n' + '\n'.join(map(str, values)) + '\n')
    # Random small and medium cases.
    for t, hi in ((100, 2000), (1000, 100000)):
        vals = [rng.randint(1, hi) for _ in range(t)]
        tests.append(f'{t}\n' + '\n'.join(map(str, vals)) + '\n')
    # One large test: 30000 queries up to 10^6.
    vals = [1000000] + [rng.randint(1, 1000000) for _ in range(29999)]
    tests.append(f'{len(vals)}\n' + '\n'.join(map(str, vals)) + '\n')
    return tests
