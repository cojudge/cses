DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given two rooted trees on the same set of nodes `1, ..., n`, both rooted at node `1`. The trees are *isomorphic* if one can be drawn to look exactly like the other: there is a bijection between their nodes that fixes the root and maps parent-child relationships (children are unordered, so subtrees may be permuted among siblings).

For each test case, determine whether the two rooted trees are isomorphic.

**Input**

- The first line contains `t`, the number of tests.
- For each test: a line with `n`, then `n - 1` lines describing the edges of the first tree, then `n - 1` lines describing the edges of the second tree. Both trees are rooted at node `1`.

**Output**

For each test, print `YES` if the rooted trees are isomorphic, otherwise print `NO`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n ≤ 10^5
- The sum of all `n` over tests is at most 10^5
'''

HINTS = ['Encode each rooted subtree bottom-up: a leaf gets a basic code, and an internal node\'s code is the sorted multiset of its children\'s codes (AHU algorithm).',
         'Two rooted trees are isomorphic exactly when their roots receive the same code in a shared dictionary.']

SAMPLES = [('2\n3\n1 2\n2 3\n1 2\n1 3\n3\n1 2\n2 3\n1 3\n3 2\n', 'NO\nYES\n')]


def gen(rng):
    def fmt(cases):
        out = [str(len(cases))]
        for n, edges1, edges2 in cases:
            out.append(str(n))
            out.extend(f'{a} {b}' for a, b in edges1)
            out.extend(f'{a} {b}' for a, b in edges2)
        return '\n'.join(out) + '\n'

    def random_rooted_tree(n):
        edges = [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]
        rng.shuffle(edges)
        return edges

    def permuted_copy(edges, n):
        tail = list(range(2, n + 1))
        rng.shuffle(tail)
        perm = [0] * (n + 1)
        perm[1] = 1
        for old in range(2, n + 1):
            perm[old] = tail[old - 2]
        copied = [(perm[a], perm[b]) for a, b in edges]
        rng.shuffle(copied)
        return copied

    sample_cases = [
        (3, [(1, 2), (2, 3)], [(1, 2), (1, 3)]),
        (3, [(1, 2), (2, 3)], [(1, 3), (3, 2)]),
    ]
    sibling_swap = (
        5,
        [(1, 2), (1, 3), (2, 4), (3, 5)],
        [(1, 3), (1, 2), (3, 5), (2, 4)],
    )
    chain_vs_star = (
        10,
        [(i, i + 1) for i in range(1, 10)],
        [(1, i) for i in range(2, 11)],
    )
    big_tree = random_rooted_tree(15000)
    medium_tree = random_rooted_tree(1000)

    return [
        fmt(sample_cases),
        fmt([sibling_swap, chain_vs_star]),
        fmt([(1000, medium_tree, permuted_copy(medium_tree, 1000))]),
        fmt([(1000, random_rooted_tree(1000), random_rooted_tree(1000))]),
        fmt([(15000, big_tree, permuted_copy(big_tree, 15000))]),
    ]
