DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A game has `n` planets, and each planet has a teleporter leading to some planet (possibly itself). You start on a planet and keep teleporting until you arrive at a planet you have already visited.

For every starting planet, find how many teleports you make.

**Input**

- The first line contains `n`. The planets are numbered `1, 2, ..., n`.
- The second line contains `n` integers `t[1], ..., t[n]`: the teleporter of planet `i` leads to planet `t[i]`.

**Output**

Print `n` integers: the answer for starting planets `1, 2, ..., n`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ t[i] ≤ n
'''

HINTS = ['The answer for a planet is the number of distinct planets you visit: its distance to the cycle plus the cycle length.',
         'Walk from each unprocessed planet until you hit a processed planet or close a new cycle, then fill in the answers backwards.']

SAMPLES = [('5\n2 4 3 1 4\n', '3 3 1 3 4\n')]


def fmt(t):
    return f'{len(t)}\n' + ' '.join(map(str, t)) + '\n'


def rho(rng, n, cycle):
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    t = [0] * (n + 1)
    for i in range(n - 1):
        t[perm[i]] = perm[i + 1]
    t[perm[n - 1]] = perm[n - cycle]
    return t[1:]


def gen(rng):
    tests = [fmt([1]), fmt([2, 1]), fmt([2, 3, 3]), fmt([rng.randint(1, 10) for _ in range(10)])]
    tests.append(fmt([rng.randint(1, 1000) for _ in range(1000)]))
    perm = list(range(1, 15001))
    rng.shuffle(perm)
    t = [0] * 15001
    for i in range(15000):
        t[perm[i]] = perm[(i + 1) % 15000]
    tests.append(fmt(t[1:]))            # one big cycle
    tests.append(fmt(rho(rng, 40000, 3)))  # very long tail
    # many small cycles with random trees
    n = 5000
    t = [0] * (n + 1)
    for v in range(1, n + 1):
        t[v] = v + 1 if v % 10 else v - 9
    for v in range(1, n + 1):
        if rng.random() < 0.5:
            t[v] = rng.randint(1, n)
    tests.append(fmt(t[1:]))
    return tests
