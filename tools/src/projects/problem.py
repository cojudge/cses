DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` projects. Project `i` runs from day `a[i]` to day `b[i]` (both days included) and pays a reward of `p[i]` if you take part in it. You can take part in at most one project on any given day, and a project must be attended in full.

What is the largest total reward you can collect?

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains three integers `a[i]`, `b[i]` and `p[i]`.

**Output**

The maximum total reward.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ b[i] ≤ 10^9
- 1 ≤ p[i] ≤ 10^9
'''

HINTS = [
    'Sort the projects by their last day. Let best[i] be the maximum reward using only the first i projects in this order.',
    'For project i, binary search for the projects that end strictly before a[i]; either skip project i or take it on top of that prefix.',
]

SAMPLES = [('4\n2 4 4\n3 6 6\n6 8 2\n5 7 3\n', '7\n')]


def case(rng, n, day_hi, len_hi, p_hi=10**9):
    lines = [str(n)]
    for _ in range(n):
        a = rng.randint(1, day_hi)
        b = min(10**9, a + rng.randint(0, len_hi))
        lines.append(f'{a} {b} {rng.randint(1, p_hi)}')
    return '\n'.join(lines) + '\n'


def gen(rng):
    return [
        '1\n1 1000000000 1000000000\n',
        '2\n1 5 3\n5 9 4\n',            # share day 5: only one can be taken
        '2\n1 4 3\n5 9 4\n',            # adjacent days: both
        '3\n1 10 100\n2 3 60\n4 5 60\n',
        '4\n7 7 5\n7 7 9\n7 7 2\n7 7 9\n',
        case(rng, 10, 30, 5, 20), case(rng, 200, 1000, 50, 1000),
        case(rng, 6000, 1000, 100),
        '8000\n' + '\n'.join(f'{i} {i} 1000000000' for i in range(1, 8001)) + '\n',
        case(rng, 8000, 1000, 1000),
        '100000\n' + '\n'.join(f'{i} {i + 50000} {i % 1000 + 1}' for i in range(1, 100001)) + '\n',
    ]


def solve(inp):
    import bisect
    d = list(map(int, inp.split()))
    n = d[0]
    proj = sorted((d[1 + 3 * i], d[2 + 3 * i], d[3 + 3 * i]) for i in range(n))  # by start day
    starts = [p[0] for p in proj]
    # best[i] = maximum reward using only projects i..n-1 (sorted by start)
    best = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        a, b, p = proj[i]
        j = bisect.bisect_right(starts, b)  # first project starting after day b
        best[i] = max(best[i + 1], p + best[j])
    return f'{best[0]}\n'
