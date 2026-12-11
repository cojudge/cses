DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and no roads at first. Each day one new two-way road is built, `m` roads in total. A component is a maximal group of cities that can all reach each other.

After each day, report the number of components and the size of the largest component.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: the road built that day joins `a` and `b`.

Every road joins two different cities.

**Output**

Print `m` lines, each with two integers: the number of components and the size of the largest component after that day.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Maintain the components with union-find, storing the size of each component at its root.',
         'A road inside an existing component changes nothing.']

SAMPLES = [('5 3\n1 2\n1 3\n4 5\n', '4 2\n3 3\n2 3\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '2 3\n1 2\n2 1\n1 2\n', '4 3\n1 2\n3 4\n2 3\n']
    def rand(n, m):
        return fmt(n, [tuple(rng.sample(range(1, n + 1), 2)) for _ in range(m)])
    tests += [rand(10, 15), rand(500, 1000), rand(2000, 2500)]
    # a long path built in order: deep trees without union by size
    n = 25000
    edges = [(i, i + 1) for i in range(1, n)]
    tests.append(fmt(n, edges + [tuple(rng.sample(range(1, n + 1), 2)) for _ in range(2000)]))
    tests.append(rand(6000, 8000))
    return tests
