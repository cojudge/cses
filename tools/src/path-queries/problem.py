DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a rooted tree with `n` nodes, numbered `1, 2, ..., n`, where node `1` is the root. Every node `s` has a value.

Process `q` operations:

- `1 s x`: set the value of node `s` to `x`.
- `2 s`: print the sum of the values on the path from the root down to node `s`, both endpoints included.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `v[1], ..., v[n]`: the initial value of each node.
- Then there are `n - 1` lines describing the edges, each with two integers `a` and `b`.
- Finally, there are `q` lines describing the operations, each either `1 s x` or `2 s`.

**Output**

For each operation of the second kind, print the requested root-to-node sum on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b, s ≤ n
- 1 ≤ v[i], x ≤ 10^9
'''

HINTS = ['Flatten the tree with a depth-first order: every subtree becomes one contiguous range of positions.',
         'Changing a node affects exactly the root-path answers of its whole subtree, so use range additions with point queries.']

SAMPLES = [('5 3\n4 2 5 2 1\n1 2\n1 3\n3 4\n3 5\n2 4\n1 3 2\n2 4\n', '11\n8\n')]


def gen(rng):
    def fmt(n, values, edges, queries):
        return (f'{n} {len(queries)}\n'
                + ' '.join(map(str, values)) + '\n'
                + ''.join(f'{a} {b}\n' for a, b in edges)
                + ''.join(' '.join(map(str, qu)) + '\n' for qu in queries))

    def chain(n):
        return [(i, i + 1) for i in range(1, n)]

    def star(n):
        return [(1, i) for i in range(2, n + 1)]

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    def random_queries(n, q, hi):
        queries = []
        for _ in range(q):
            if rng.random() < 0.5:
                queries.append((1, rng.randint(1, n), rng.randint(1, hi)))
            else:
                queries.append((2, rng.randint(1, n)))
        return queries

    max_queries = [(2, 100000), (1, 1, 100), (2, 100000), (2, 1), (1, 100000, 7), (2, 100000)]
    max_queries += random_queries(100000, 99994, 100)

    big_values = [10 ** 9] * 1000
    big_queries = [(2, 1000), (1, 1, 1), (2, 1000), (2, 1), (1, 1000, 5), (2, 1000), (2, 999)]

    return [
        fmt(1, [7], [], [(2, 1), (1, 1, 1000000000), (2, 1)]),
        fmt(5, [10, 20, 30, 40, 50], chain(5),
            [(2, 3), (1, 3, 300), (2, 3), (2, 5), (1, 1, 1), (2, 5)]),
        fmt(6, [1, 2, 3, 4, 5, 6], star(6),
            [(2, 4), (1, 1, 100), (2, 4), (2, 6), (1, 4, 40), (2, 4)]),
        fmt(1000, big_values, chain(1000), big_queries),
        fmt(1000, [rng.randint(1, 10 ** 9) for _ in range(1000)],
            random_tree(1000), random_queries(1000, 1000, 10 ** 9)),
        fmt(6000, [rng.randint(1, 100) for _ in range(6000)],
            random_tree(6000), random_queries(6000, 6000, 100)),
        fmt(100000, [rng.randint(1, 100) for _ in range(100000)],
            chain(100000), max_queries),
    ]
