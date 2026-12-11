DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A company has `n` employees, numbered `1, 2, ..., n`, forming a hierarchy: employee `1` is the general director, and every other employee has exactly one direct boss. Following boss links from any employee leads up to the general director.

An employee `c` is a common boss of `a` and `b` if `c` is `a` or a boss above `a`, and likewise for `b`. Answer `q` questions asking for the lowest (deepest) common boss of two employees.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n - 1` integers `e[2], ..., e[n]`: for each employee `2, 3, ..., n`, their direct boss.
- Then there are `q` lines, each with two integers `a` and `b`.

**Output**

For each question, print the lowest common boss of `a` and `b`. Each answer on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ e[i] ≤ i - 1
- 1 ≤ a, b ≤ n
'''

HINTS = ['Binary lifting: lift the deeper employee to the same depth, then lift both together whenever their 2^j ancestors differ.']

SAMPLES = [('5 3\n1 1 3 3\n4 5\n2 5\n1 4\n', '3\n1\n1\n')]


def gen(rng):
    def fmt(n, parents, queries):
        return (f'{n} {len(queries)}\n' + ' '.join(map(str, parents)) + '\n'
                + ''.join(f'{a} {b}\n' for a, b in queries))

    def chain(n):
        return list(range(1, n))

    def star(n):
        return [1] * (n - 1)

    def balanced(n):
        return [i // 2 for i in range(2, n + 1)]

    def random_parents(n):
        return [rng.randint(1, i - 1) for i in range(2, n + 1)]

    def random_queries(n, q):
        return [(rng.randint(1, n), rng.randint(1, n)) for _ in range(q)]

    big_queries = [(200000, 1)] * 200000

    return [
        fmt(1, [], [(1, 1), (1, 1)]),
        fmt(5, chain(5), [(5, 3), (1, 5), (5, 5), (2, 4), (3, 3)]),
        fmt(6, star(6), [(2, 3), (6, 6), (1, 4), (5, 2)]),
        fmt(15, balanced(15), [(8, 9), (14, 15), (8, 15), (15, 15), (4, 6)]),
        fmt(1000, random_parents(1000), random_queries(1000, 1000)),
        fmt(8000, random_parents(8000), random_queries(8000, 8000)),
        fmt(200000, chain(200000), big_queries),
    ]
