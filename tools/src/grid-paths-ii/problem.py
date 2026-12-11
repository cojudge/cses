DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
On an `n x n` grid, move from the top-left square `(1, 1)` to the bottom-right square `(n, n)` by steps right or down, never stepping on a trap square. There are `m` traps, none on the start or target square. Count the paths modulo `1\\,000\\,000\\,007`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains `y x`, the row and column of a trap.

**Output**

Print the number of paths modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ n ≤ 10^6
- 1 ≤ m ≤ 1000
- 1 ≤ y, x ≤ n
- no trap lies on `(1, 1)` or `(n, n)`, and each square has at most one trap
'''

HINTS = ['Sort the traps by coordinate sum. The number of paths to a trap avoiding earlier traps is the binomial path count from the start minus those routed through earlier traps.']

SAMPLES = [('3 1\n2 2\n', '2\n')]


def gen(rng):
    def make(n, traps):
        lines = [f"{n} {len(traps)}"]
        lines += [f"{y} {x}" for y, x in traps]
        return "\n".join(lines) + "\n"

    def random_traps(n, m):
        traps = set()
        while len(traps) < m:
            y = rng.randint(1, n)
            x = rng.randint(1, n)
            if (y, x) != (1, 1) and (y, x) != (n, n):
                traps.add((y, x))
        return sorted(traps)

    tests = [
        make(3, [(2, 2)]),
        make(2, [(1, 2)]),
        make(2, [(2, 1)]),
        make(3, [(1, 2), (2, 1)]),
        make(4, [(1, 4), (4, 1), (2, 2), (3, 3)]),
        make(5, [(2, 3), (3, 2), (3, 4), (4, 3)]),
    ]
    tests.append(make(100, random_traps(100, 200)))
    # One maximum-size test: n = 10^6 with m = 1000 traps.
    tests.append(make(1000000, random_traps(1000000, 1000)))
    return tests


def solve(inp):
    MOD = 1000000007
    data = list(map(int, inp.split()))
    n, m = data[0], data[1]
    traps = [(data[2 + 2 * i], data[3 + 2 * i]) for i in range(m)]

    fact = [1] * (2 * n + 1)
    for i in range(1, 2 * n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (2 * n + 1)
    if n:
        inv_fact[2 * n] = pow(fact[2 * n], MOD - 2, MOD)
        for i in range(2 * n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

    def paths_between(y1, x1, y2, x2):
        dy = y2 - y1
        dx = x2 - x1
        if dy < 0 or dx < 0:
            return 0
        return fact[dx + dy] * inv_fact[dy] % MOD * inv_fact[dx] % MOD

    traps.sort(key=lambda p: (p[0] + p[1], p[0]))
    dp = []
    for y, x in traps:
        ways = paths_between(1, 1, y, x)
        for (py, px), prev_ways in zip(traps, dp):
            ways = (ways - prev_ways * paths_between(py, px, y, x)) % MOD
        dp.append(ways)

    answer = paths_between(1, 1, n, n)
    for (py, px), prev_ways in zip(traps, dp):
        answer = (answer - prev_ways * paths_between(py, px, n, n)) % MOD
    return f'{answer % MOD}\n'
