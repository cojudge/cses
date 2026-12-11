DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
There are `2n` boxes in a line. Exactly two adjacent boxes are empty, and every other box contains a letter `A` or `B`, with each letter appearing exactly `n - 1` times. In one turn, choose any two adjacent boxes that both contain letters and move those two letters into the two (adjacent) empty boxes, preserving their order; the boxes they came from become empty. Goal: reach a position where all `A`s appear before all `B`s (the empty boxes may be anywhere). It is guaranteed that a solution with at most `10n` turns exists whenever any solution exists.

**Input**

- The first line contains `n`.
- The second line contains a string of length `2n` over `A`, `B`, `.` (exactly two adjacent dots).

**Output**

If unsolvable, print only `-1`. Otherwise print `k`, the number of turns (`k <= 1000`), followed by `k` lines, each giving the whole string after that turn. Any valid sequence may be printed.

**Constraints:**

- 1 ≤ n ≤ 100
'''

HINTS = ['Work with the letter sequence plus the gap index: a move extracts an adjacent letter pair and inserts it at the gap; walking the gap by two positions leaves the letter sequence unchanged.',
         'Fix letters from the left: walk the gap to the target position (flipping gap parity with a dummy extraction in the unfixed suffix when needed), then extract a pair starting with the needed letter into the gap.']

SAMPLES = [
    ('3\nAB..BA\n', '2\nABBA..\nA..ABB\n'),
    ('3\nABAB..\n', '-1\n'),
]


def gen(rng):
    def fmt(s):
        n = len(s) // 2
        return f'{n}\n{s}\n'

    def random_string(n):
        letters = ['A'] * (n - 1) + ['B'] * (n - 1)
        rng.shuffle(letters)
        gap = rng.randint(0, 2 * n - 2)
        return ''.join(letters[:gap]) + '..' + ''.join(letters[gap:])

    hundred = ''.join(['B'] * 99 + ['A'] * 99)
    hundred = hundred[:50] + '..' + hundred[50:]
    alternating50 = ''.join('AB'[i % 2] for i in range(98))
    alternating50 = alternating50[:49] + '..' + alternating50[49:]

    return [
        fmt('..'),
        fmt('A..B'),
        fmt(random_string(3)),
        fmt(random_string(10)),
        fmt(random_string(50)),
        fmt(alternating50),
        fmt(hundred),
    ]
