DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` one-way flights. You want to travel from city `1` to city `n` and visit every city exactly once along the way. How many such routes are there?

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

**Output**

Print the number of routes modulo `10^9+7`.

**Constraints:**

- 2 ≤ n ≤ 20
- 1 ≤ m ≤ n^2
- 1 ≤ a, b ≤ n
'''

HINTS = ['Bitmask DP: ways[mask][v] = number of routes starting at city 1 that visit exactly the cities in mask and end at v.',
         'Only masks containing city 1 matter, and city n may only be added last.']

SAMPLES = [('4 6\n1 2\n1 3\n2 3\n3 2\n2 4\n3 4\n', '2\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def rand(rng, n, p):
    edges = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b and rng.random() < p]
    if not edges:
        edges = [(1, n)]
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '2 1\n2 1\n', '3 2\n1 3\n3 2\n', '3 3\n1 2\n2 3\n1 3\n']
    tests += [rand(rng, 6, 0.5), rand(rng, 10, 0.4), rand(rng, 15, 0.7), rand(rng, 18, 0.3)]
    # complete graph on 20 cities: 18! routes, needs the modulus
    tests.append(fmt(20, [(a, b) for a in range(1, 21) for b in range(1, 21) if a != b]))
    return tests
