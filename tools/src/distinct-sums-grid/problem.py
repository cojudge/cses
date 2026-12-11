DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Construct an `n × n` grid of integers such that:

- each of the integers `1, 2, ..., n` occurs exactly `n` times in the grid, and
- the `n` row sums and the `n` column sums are `2n` pairwise different numbers.

**Input**

A single line with the integer `n`.

**Output**

Print the grid as `n` lines of `n` integers, or print `IMPOSSIBLE` if no such grid exists. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 1000
'''

HINTS = [
    'Small cases matter: check by hand (or by brute force) which tiny n have no solution at all.',
    'Fill the values in increasing order along anti-diagonals. This already separates almost all sums; fix the few remaining collisions by swapping cells while the number of equal sums does not grow.',
]

SAMPLES = [('5\n', '2 3 1 1 1\n1 5 5 3 3\n2 3 5 2 4\n5 4 5 4 1\n2 3 4 4 2\n')]


def gen(rng):
    return [f'{n}\n' for n in [1, 2, 3, 4, 6, 7, 9, 21, 100, 255, 1000]]
