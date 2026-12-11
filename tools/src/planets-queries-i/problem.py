DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A game has `n` planets, and each planet has a teleporter leading to some planet (possibly itself). Answer `q` queries: if you start on planet `x` and use teleporters `k` times in a row, on which planet do you end?

**Input**

- The first line contains `n` and `q`. The planets are numbered `1, 2, ..., n`.
- The second line contains `n` integers `t[1], ..., t[n]`: the teleporter of planet `i` leads to planet `t[i]`.
- Each of the next `q` lines contains two integers `x` and `k`.

**Output**

For each query print the planet you end on.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i] ≤ n
- 1 ≤ x ≤ n
- 0 ≤ k ≤ 10^9
'''

HINTS = ['Precompute where 2^j teleports lead from every planet (binary lifting).',
         'Answer a query by combining the jumps for the set bits of k.']

SAMPLES = [('4 3\n2 1 1 4\n1 2\n3 4\n4 1\n', '1\n2\n4\n')]


def fmt(t, qs):
    return f'{len(t)} {len(qs)}\n' + ' '.join(map(str, t)) + '\n' + ''.join(f'{x} {k}\n' for x, k in qs)


def rho(rng, n, cycle):
    """A long tail feeding a cycle, with labels shuffled."""
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    t = [0] * (n + 1)
    for i in range(n - 1):
        t[perm[i]] = perm[i + 1]
    t[perm[n - 1]] = perm[n - cycle]
    return t[1:]


def gen(rng):
    tests = ['1 3\n1\n1 0\n1 1\n1 1000000000\n']
    def qs(n, q, kmax):
        return [(rng.randint(1, n), rng.randint(0, kmax)) for _ in range(q)]
    tests.append(fmt([rng.randint(1, 8) for _ in range(8)], qs(8, 30, 20)))
    tests.append(fmt([rng.randint(1, 1000) for _ in range(1000)], qs(1000, 1000, 10**9)))
    t = rho(rng, 40000, 777)
    tests.append(fmt(t, [(rng.randint(1, 40000), rng.choice([0, 1, 2, 10, 100, 1000, 39999, 2**20, 2**20 + 12345, 10**9])) for _ in range(40000)]))
    tests.append(fmt(rho(rng, 3000, 1), [(rng.randint(1, 3000), rng.choice([0, 1, 2999, 3000, 10**9])) for _ in range(2000)]))
    n = 3000
    t = rho(rng, n, 991)
    tests.append(fmt(t, [(rng.randint(1, n), rng.randint(0, 10**6)) for _ in range(1500)]))
    return tests
