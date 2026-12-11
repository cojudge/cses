DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given `n` ranges `[x[i], y[i]]`. A range `[a, b]` contains a range `[c, d]` if `a ≤ c` and `d ≤ b`.

For every range, determine whether it contains some other range, and whether it is contained in some other range.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `x[i]` and `y[i]`.

**Output**

Print two lines, each with `n` integers in input order:

- the first line has 1 for each range that contains another range, and 0 otherwise;
- the second line has 1 for each range that is contained in another range, and 0 otherwise.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] < y[i] ≤ 10^9
- No range appears more than once in the input.
'''

HINTS = ['Sort by start ascending and, for equal starts, by end descending. Then a range contains another iff some later range in this order has a smaller or equal end, and symmetrically for being contained.']

SAMPLES = [('4\n1 6\n2 4\n4 8\n3 6\n', '1 0 0 0\n0 1 0 1\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def ranges(n, hi):
        seen = set()
        while len(seen) < n:
            a, b = rng.randint(1, hi - 1), rng.randint(1, hi)
            if a < b:
                seen.add((a, b))
        out = sorted(seen)
        rng.shuffle(out)
        return out
    def case(rs):
        return f"{len(rs)}\n" + "\n".join(f"{a} {b}" for a, b in rs) + "\n"
    big = 200000
    return [
        '1\n1 2\n', '2\n1 5\n1 3\n', '2\n1 5\n2 5\n', '3\n1 4\n1 5\n1 6\n',
        case(ranges(6, 8)), case(ranges(20, 12)), case(ranges(200, 40)),
        case(ranges(5000, 200)), case(ranges(80000, 10**6)),
    ]
