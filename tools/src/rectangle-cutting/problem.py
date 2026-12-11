DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You have an `a × b` rectangle and want to cut it into squares. In one move you pick one rectangle and cut it into two rectangles with a straight cut parallel to a side, so that all side lengths stay integers. The squares may have different sizes.

Find the minimum number of moves needed to turn the whole rectangle into squares.

**Input**

A single line with two integers `a` and `b`.

**Output**

The minimum number of moves.

**Constraints:**

- 1 ≤ a, b ≤ 500
'''

HINTS = ['Let f[a][b] be the answer for an a × b rectangle; f = 0 for squares. Try every first cut, horizontal or vertical.']

SAMPLES = [('3 5\n', '3\n')]


def gen(rng):
    tests = ['1 1\n', '1 2\n', '2 1\n', '1 500\n', '500 1\n', '4 4\n', '7 13\n', '13 7\n',
             '16 9\n', '100 99\n', '500 499\n', '499 500\n', '500 500\n', '321 483\n']
    return tests
