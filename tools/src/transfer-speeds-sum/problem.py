DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A network of `n` computers is connected by `n − 1` connections so that every pair of computers can communicate (the network is a tree). Each connection has a transfer speed. The transfer speed `d(a, b)` between two computers is the speed of the slowest connection on the route between them.

Compute the sum of `d(a, b)` over all pairs of computers `a < b`.

**Input**

- The first line contains `n`. The computers are numbered `1, 2, ..., n`.
- Each of the next `n − 1` lines contains three integers `a`, `b`, `x`: a connection between `a` and `b` with speed `x`.

**Output**

Print the sum of transfer speeds.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x ≤ 10^6
'''

HINTS = ['Add the connections from the fastest to the slowest, merging components with union-find.',
         'When a connection of speed x joins components of sizes p and q, exactly p·q pairs get x as their slowest connection. The total can reach about 2·10^16.']

SAMPLES = [('4\n1 2 5\n2 3 1\n2 4 2\n', '12\n')]


def tree(rng, n, xmax, shape='random'):
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = []
    for i in range(1, n):
        if shape == 'path':
            j = i - 1
        elif shape == 'star':
            j = 0
        else:
            j = rng.randrange(max(0, i - 50), i)
        edges.append((perm[i], perm[j], rng.randint(1, xmax)))
    rng.shuffle(edges)
    return f'{n}\n' + ''.join(f'{a} {b} {x}\n' for a, b, x in edges)


def gen(rng):
    return ['1\n', '2\n1 2 1000000\n', tree(rng, 10, 5), tree(rng, 1000, 10**6, 'star'), tree(rng, 2000, 3, 'path'),
            tree(rng, 15000, 10**6, 'path')]   # long path: sum far beyond 32 bits
