DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
In how many ways can an `n × m` grid be covered completely, without overlaps, by dominoes of size `1 × 2` and `2 × 1`?

**Input**

A single line with two integers `n` and `m`.

**Output**

The number of tilings modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 10
- 1 ≤ m ≤ 1000
'''

HINTS = [
    'Fill the grid column by column. A column boundary is described by a bitmask of the n cells that are already covered by horizontal dominoes sticking out of the previous column.',
    'Process one cell at a time ("broken profile") so each step has only two or three transitions per mask.',
]

SAMPLES = [('4 7\n', '781\n')]


def gen(rng):
    return [f'{n} {m}\n' for n, m in [(1, 1), (1, 2), (2, 1), (1, 1000), (1, 999), (2, 1000), (3, 3),
                                       (5, 5), (8, 8), (9, 7), (3, 1000), (10, 999), (7, 1000), (10, 1000)]]
