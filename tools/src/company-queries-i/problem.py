DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A company has `n` employees, numbered `1, 2, ..., n`, forming a hierarchy: employee `1` is the general director, and every other employee has exactly one direct boss. Following boss links from any employee leads up to the general director.

Answer `q` questions. Each question names an employee `x` and a number `k`, and asks who is the boss of `x` exactly `k` levels higher up — the direct boss is 1 level higher, that boss's boss is 2 levels higher, and so on. If climbing `k` levels would go above the general director, there is no such boss.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n - 1` integers `e[2], ..., e[n]`: for each employee `2, 3, ..., n`, their direct boss.
- Then there are `q` lines, each with two integers `x` and `k`.

**Output**

For each question, print the employee number of the boss `k` levels above `x`, or `-1` if no such boss exists. Each answer on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ e[i] ≤ i - 1
- 1 ≤ x ≤ n
- 1 ≤ k ≤ n
'''

HINTS = ['Binary lifting: precompute each employee\'s 2^j-th ancestor for all j, then jump up by the set bits of k.']

SAMPLES = [('5 3\n1 1 3 3\n4 1\n4 2\n4 3\n', '3\n1\n-1\n')]


def gen(rng):
    def fmt(n, parents, queries):
        return (f'{n} {len(queries)}\n' + ' '.join(map(str, parents)) + '\n'
                + ''.join(f'{x} {k}\n' for x, k in queries))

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

    big_queries = [(135000, 134999)] * 200000

    return [
        fmt(1, [], [(1, 1), (1, 1)]),
        fmt(5, chain(5), [(5, 1), (5, 4), (5, 5), (1, 1), (3, 2)]),
        fmt(6, star(6), [(4, 1), (4, 2), (1, 1), (6, 1)]),
        fmt(15, balanced(15), [(15, 1), (15, 3), (15, 4), (8, 2), (1, 3)]),
        fmt(1000, random_parents(1000), random_queries(1000, 1000)),
        fmt(8000, random_parents(8000), random_queries(8000, 8000)),
        fmt(200000, chain(200000), big_queries),
    ]
