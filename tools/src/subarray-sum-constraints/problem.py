DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
Construct an array `x1, ..., xn` of integers satisfying `m` constraints of the form: the sum `xl + ... + xr` equals `s`. If no such array exists (within the required bound `|xi| <= 10^15`), print `NO`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains three integers `l r s`: the sum of `x[l..r]` must equal `s`.

**Output**

If a solution exists, print `YES` on the first line and the array `x1, ..., xn` on the second line. Any valid solution may be printed. Otherwise print only `NO`.

**Constraints:**

- 1 ≤ n ≤ 5000
- 0 ≤ m ≤ 2·10^5
- 1 ≤ l ≤ r ≤ n
- -10^9 ≤ s ≤ 10^9
'''

HINTS = ['Introduce prefix sums p0=0, pi = x1+...+xi; each constraint becomes pr - p(l-1) = s, a difference constraint between two prefix variables.',
         'Components linked by constraints are determined up to a constant per component (weighted DSU with potentials); check consistency and read off differences, shifting each component so all xi stay within bounds.']

SAMPLES = [('5 3\n1 3 3\n3 5 3\n4 4 -1\n', 'YES\n0 2 1 -1 3\n')]


def gen(rng):
    def fmt(n, cons):
        return f'{n} {len(cons)}\n' + ''.join(f'{l} {r} {s}\n' for l, r, s in cons)

    def consistent(n, count):
        xs = [rng.randint(-10, 10) for _ in range(n)]
        pref = [0]
        for v in xs:
            pref.append(pref[-1] + v)
        cons = []
        for _ in range(count):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            cons.append((l, r, pref[r] - pref[l - 1]))
        rng.shuffle(cons)
        return cons

    def inconsistent():
        return [(1, 2, 5), (1, 1, 1), (2, 2, 1)]

    return [
        fmt(5, [(1, 3, 3), (3, 5, 3), (4, 4, -1)]),
        fmt(3, inconsistent()),
        fmt(1, [(1, 1, 7), (1, 1, 7)]),
        fmt(1, [(1, 1, 7), (1, 1, 8)]),
        fmt(10, []),
        fmt(1000, consistent(1000, 2000)),
        '60000 60000\n' + '\n'.join(f'{i} {i} {s}' for i, s in zip(range(60000, 0, -1), [rng.randint(-10, 10) for _ in range(60000)])) + '\n',
    ]
