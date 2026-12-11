DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
You are given `n` linear equations in `m` unknowns `x[1], ..., x[m]`, all taken modulo the prime `P = 10^9+7`:

`a[i][1]·x[1] + a[i][2]·x[2] + ... + a[i][m]·x[m] ≡ b[i] (mod P)` for `i = 1, ..., n`.

Find any values `0 ≤ x[j] < P` that satisfy all equations.

**Input**

- The first line contains `n` and `m`.
- Each of the next `n` lines contains `m + 1` integers `a[i][1], ..., a[i][m], b[i]`.

**Output**

Print `m` integers `x[1], ..., x[m]` with `0 ≤ x[j] < 10^9+7` satisfying all equations. If there are several solutions, print any of them.

If no solution exists, print only `-1`.

**Constraints:**

- 1 ≤ n, m ≤ 500
- 0 ≤ a[i][j], b[i] < 10^9+7
'''

HINTS = ['Gaussian elimination works over any field, and arithmetic modulo a prime is a field: divide by multiplying with the modular inverse (Fermat).',
         'After elimination, a row with all-zero coefficients but non-zero right side means no solution; free variables can be set to 0.']

SAMPLES = [('3 3\n2 0 1 7\n1 2 0 0\n1 3 1 2\n', '2 1000000006 3\n')]

P = 10**9 + 7


def system(rng, n, m, rank=None, consistent=True, small=False):
    """Random system; rows beyond `rank` are combinations of the first ones."""
    hi = 5 if small else P - 1
    r = min(n, m) if rank is None else rank
    base = [[rng.randint(0, hi) for _ in range(m)] for _ in range(r)]
    rows = []
    for i in range(n):
        if i < r:
            rows.append(base[i][:])
        else:
            c = [rng.randint(0, hi) for _ in range(r)]
            rows.append([sum(c[t] * base[t][j] for t in range(r)) % P for j in range(m)])
    x = [rng.randint(0, P - 1) for _ in range(m)]
    b = [sum(rows[i][j] * x[j] for j in range(m)) % P for i in range(n)]
    if not consistent:
        b[-1] = (b[-1] + 1) % P   # the last row is dependent (when n > rank), so this breaks it
    rng.shuffle(order := list(range(n)))
    return f'{n} {m}\n' + ''.join(' '.join(map(str, rows[i] + [b[i]])) + '\n' for i in order)


def gen(rng):
    return ['1 1\n0 0\n', '1 1\n0 5\n', '1 1\n3 1\n', '2 3\n1 1 1 3\n2 2 2 6\n', '2 1\n1 1\n1 2\n',
            system(rng, 4, 4, small=True), system(rng, 6, 4, rank=3), system(rng, 6, 4, rank=3, consistent=False),
            system(rng, 3, 8), system(rng, 50, 50, rank=30, small=True), system(rng, 80, 60, rank=40, consistent=False),
            system(rng, 150, 150)]
