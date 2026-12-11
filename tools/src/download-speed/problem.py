DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A network has `n` computers and `m` one-way connections. Each connection sends data from computer `a` to computer `b` at a speed of at most `c`. Data may be split and routed along many paths at once. Computer `1` is a server and computer `n` wants to download from it.

What is the maximum total download speed?

**Input**

- The first line contains `n` and `m`. The computers are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a connection from `a` to `b` with capacity `c`.

**Output**

Print the maximum download speed.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['This is a maximum flow from computer 1 to computer n.',
         'Use Edmonds–Karp or Dinic with 64-bit capacities; the answer can exceed 32 bits.']

SAMPLES = [('4 5\n1 2 3\n2 4 2\n1 3 4\n3 4 5\n4 1 3\n', '6\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)


def gen(rng):
    tests = ['2 1\n2 1 7\n', '2 3\n1 2 1000000000\n1 2 1000000000\n1 2 1000000000\n',
             '4 5\n1 2 1\n1 3 1\n2 3 1\n2 4 1\n3 4 1\n',
             # the path 1-2-3-4 must be partly undone through a residual edge
             '4 5\n1 2 1\n2 3 1\n3 4 1\n1 3 1\n2 4 1\n']
    def rand(n, m, cmax):
        return fmt(n, [(rng.randint(1, n), rng.randint(1, n), rng.randint(1, cmax)) for _ in range(m)])
    tests += [rand(10, 30, 10), rand(100, 400, 10**9), rand(500, 1000, 10**9)]
    # layered network: many augmenting paths of equal length
    n = 500
    layers = [list(range(2 + 50 * i, 2 + 50 * (i + 1))) for i in range(9)]
    edges = [(1, v, 10**9) for v in layers[0]] + [(v, n, 10**9) for v in layers[-1]]
    while len(edges) < 1000:
        i = rng.randrange(8)
        edges.append((rng.choice(layers[i]), rng.choice(layers[i + 1]), rng.randint(1, 10**9)))
    tests.append(fmt(n, edges))
    # many parallel unit paths in a long chain-like structure
    edges = []
    for k in range(3):
        prev = 1
        for j in range(160):
            v = 2 + k * 166 + j
            edges.append((prev, v, 1000000000 - k))
            prev = v
        edges.append((prev, 500, 1000000000 - k))
    tests.append(fmt(500, edges))
    return tests
