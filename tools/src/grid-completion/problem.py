DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You want to fill an `n × n` grid so that every row and every column contains exactly one letter `A` and exactly one letter `B`; all other squares stay empty, and a square holds at most one letter. Some letters are already placed. In how many ways can the grid be completed?

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `n` characters: `.` for an empty square, `A` or `B` for a placed letter.

It is guaranteed that no row or column contains more than one `A` or more than one `B`.

**Output**

The number of completions modulo `10^9 + 7`.

**Constraints:**

- 2 ≤ n ≤ 500
'''

HINTS = [
    'The A squares form a permutation and so do the B squares; ignoring the rule that a square holds one letter, the two permutations can be completed independently.',
    'Use inclusion–exclusion over the set of squares that would receive both letters. Classify candidate squares: empty squares whose row and column contain no letter at all, squares holding an A whose row and column have no B, and vice versa.',
]

SAMPLES = [('5\n.....\n..AB.\n.....\nB....\n...A.\n', '16\n')]


def grid_case(rng, n, pa, pb):
    sa = list(range(n)); rng.shuffle(sa)
    sb = list(range(n)); rng.shuffle(sb)
    g = [['.'] * n for _ in range(n)]
    for i in range(n):
        if rng.random() < pa:
            g[i][sa[i]] = 'A'
    for i in range(n):
        if rng.random() < pb and g[i][sb[i]] == '.':
            g[i][sb[i]] = 'B'
    return f'{n}\n' + ''.join(''.join(r) + '\n' for r in g)


def gen(rng):
    return [
        '2\n..\n..\n', '2\nA.\n.B\n', '2\nAB\n..\n', '3\n...\n...\n...\n',
        grid_case(rng, 4, 0.3, 0.3), grid_case(rng, 6, 0.5, 0.2), grid_case(rng, 8, 0.0, 0.6),
        grid_case(rng, 50, 0.4, 0.4), grid_case(rng, 200, 0.1, 0.1),
        grid_case(rng, 500, 0.0, 0.0), grid_case(rng, 500, 0.3, 0.5),
    ]


def solve(inp):
    lines = inp.split()
    n = int(lines[0]); g = lines[1:1 + n]
    if n <= 4:  # brute force over both permutations
        from itertools import permutations
        cnt = 0
        perms = list(permutations(range(n)))
        okA = [p for p in perms if all(g[i][j] != 'B' and (('A' not in g[i]) or g[i][j] == 'A') and
                                         all(g[r][j] != 'A' or r == i for r in range(n)) for i, j in enumerate(p))]
        okB = [p for p in perms if all(g[i][j] != 'A' and (('B' not in g[i]) or g[i][j] == 'B') and
                                         all(g[r][j] != 'B' or r == i for r in range(n)) for i, j in enumerate(p))]
        for a in okA:
            for b in okB:
                if all(a[i] != b[i] for i in range(n)):
                    cnt += 1
        return f'{cnt % (10**9 + 7)}\n'
    M = 10**9 + 7
    from math import comb, factorial
    row_a = [('A' in g[i]) for i in range(n)]; row_b = [('B' in g[i]) for i in range(n)]
    col_a = [any(g[i][j] == 'A' for i in range(n)) for j in range(n)]
    col_b = [any(g[i][j] == 'B' for i in range(n)) for j in range(n)]
    free_a = n - sum(row_a); free_b = n - sum(row_b)
    r = sum(1 for i in range(n) if not row_a[i] and not row_b[i])
    c = sum(1 for j in range(n) if not col_a[j] and not col_b[j])
    pa = sum(1 for i in range(n) for j in range(n) if g[i][j] == 'A' and not row_b[i] and not col_b[j])
    pb = sum(1 for i in range(n) for j in range(n) if g[i][j] == 'B' and not row_a[i] and not col_a[j])

    def fill(m, p):  # permutations of m free rows avoiding p forced-collision squares
        return sum((-1) ** y * comb(p, y) * factorial(m - y) for y in range(min(p, m) + 1))
    total = 0
    for k in range(min(r, c) + 1):
        total += (-1) ** k * comb(r, k) * comb(c, k) * factorial(k) * fill(free_a - k, pb) * fill(free_b - k, pa)
    return f'{total % M}\n'
