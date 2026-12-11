DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given two *unrooted* trees on the same set of nodes `1, ..., n`. The trees are *isomorphic* if one can be drawn to look exactly like the other: there is a bijection between their nodes that maps edges to edges (there is no distinguished root that must be preserved).

For each test case, determine whether the two unrooted trees are isomorphic.

**Input**

- The first line contains `t`, the number of tests.
- For each test: a line with `n`, then `n - 1` lines describing the edges of the first tree, then `n - 1` lines describing the edges of the second tree.

**Output**

For each test, print `YES` if the trees are isomorphic, otherwise print `NO`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n ≤ 10^5
- The sum of all `n` over tests is at most 10^5
'''

HINTS = ['Find each tree\'s center(s) by repeatedly stripping leaves; isomorphic trees have the same center structure.',
         'Root each tree at its center (with a virtual root joining the two centers of a bicentral tree) and compare AHU codes.']

SAMPLES = [('2\n3\n1 2\n2 3\n1 2\n1 3\n3\n1 2\n2 3\n1 3\n3 2\n', 'YES\nYES\n')]


def gen(rng):
    def fmt(cases):
        out = [str(len(cases))]
        for n, edges1, edges2 in cases:
            out.append(str(n))
            out.extend(f'{a} {b}' for a, b in edges1)
            out.extend(f'{a} {b}' for a, b in edges2)
        return '\n'.join(out) + '\n'

    def random_tree(n):
        edges = [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]
        rng.shuffle(edges)
        return edges

    def permuted_copy(edges, n):
        perm = list(range(1, n + 1))
        rng.shuffle(perm)
        copied = [(perm[a - 1], perm[b - 1]) for a, b in edges]
        rng.shuffle(copied)
        return copied

    sample_cases = [
        (3, [(1, 2), (2, 3)], [(1, 2), (1, 3)]),
        (3, [(1, 2), (2, 3)], [(1, 3), (3, 2)]),
    ]
    same_degree_noniso = (
        6,
        [(4, 1), (5, 1), (1, 2), (2, 3), (3, 6)],
        [(4, 1), (5, 2), (2, 1), (1, 3), (3, 6)],
    )
    path_vs_star = (
        4,
        [(1, 2), (2, 3), (3, 4)],
        [(1, 2), (1, 3), (1, 4)],
    )
    big_tree = random_tree(15000)
    medium_tree = random_tree(1000)

    return [
        fmt(sample_cases),
        fmt([same_degree_noniso, path_vs_star]),
        fmt([(1000, medium_tree, permuted_copy(medium_tree, 1000))]),
        fmt([(1000, random_tree(1000), random_tree(1000))]),
        fmt([(15000, big_tree, permuted_copy(big_tree, 15000))]),
    ]
