DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
A game has `n` planets, and each planet has a teleporter leading to some planet (possibly itself). Answer `q` queries: you are on planet `a` and want to reach planet `b`. What is the minimum number of teleports needed?

**Input**

- The first line contains `n` and `q`. The planets are numbered `1, 2, ..., n`.
- The second line contains `n` integers `t[1], ..., t[n]`: the teleporter of planet `i` leads to planet `t[i]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query print the minimum number of teleports, or `-1` if `b` cannot be reached from `a`.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i] ≤ n
- 1 ≤ a, b ≤ n
'''

HINTS = ['The graph is a set of cycles with trees hanging into them. For each planet compute its distance to its cycle, the cycle planet where it arrives, and positions along each cycle.',
         'If b is on a cycle, a must reach the same cycle; otherwise b must lie on the path from a to its cycle (an ancestor in the tree).']

SAMPLES = [('5 3\n2 3 2 3 2\n1 2\n1 3\n1 4\n', '1\n2\n-1\n')]


def fmt(t, qs):
    return f'{len(t)} {len(qs)}\n' + ' '.join(map(str, t)) + '\n' + ''.join(f'{a} {b}\n' for a, b in qs)


def queries(rng, t, q, walk):
    n = len(t)
    res = []
    for _ in range(q):
        a = rng.randint(1, n)
        if rng.random() < 0.3:
            res.append((a, rng.randint(1, n)))
        else:
            b = a
            for _ in range(rng.randint(0, walk)):
                b = t[b - 1]
            res.append((a, b) if rng.random() < 0.85 else (b, a))
    return res


def forest(rng, n, cycles, maxlen):
    """Several cycles, every other planet points to an earlier planet (trees)."""
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    t = [0] * (n + 1)
    i = 0
    for _ in range(cycles):
        L = rng.randint(1, maxlen)
        for j in range(L):
            t[perm[i + j]] = perm[i + (j + 1) % L]
        i += L
    for j in range(i, n):
        t[perm[j]] = perm[rng.randrange(max(0, j - 5), j)]
    return t[1:]


def gen(rng):
    tests = ['1 2\n1\n1 1\n1 1\n',
             '2 4\n2 2\n1 2\n2 1\n1 1\n2 2\n',
             '4 6\n2 3 4 2\n1 4\n4 3\n3 2\n2 1\n1 1\n4 2\n']
    t = forest(rng, 10, 2, 3)
    tests.append(fmt(t, queries(rng, t, 40, 6)))
    t = forest(rng, 1000, 5, 50)
    tests.append(fmt(t, queries(rng, t, 2000, 60)))
    t = forest(rng, 3000, 10, 200)
    tests.append(fmt(t, queries(rng, t, 2000, 300)))
    # two trees hanging into one cycle: same cycle but different branches
    t = [2, 3, 1, 1, 4, 2, 6]
    tests.append(fmt(t, [(a, b) for a in range(1, 8) for b in range(1, 8)]))
    # maximum: long tail into a big cycle
    n = 20000
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    t = [0] * (n + 1)
    tail = 10000
    for i in range(n - 1):
        t[perm[i]] = perm[i + 1]
    t[perm[n - 1]] = perm[tail]
    qs = []
    for _ in range(80000):
        i = rng.randrange(1000)
        j = rng.choice([rng.randrange(i, n), rng.randrange(n)])
        qs.append((perm[i], perm[j]))
    tests.append(fmt(t[1:], qs))
    return tests
