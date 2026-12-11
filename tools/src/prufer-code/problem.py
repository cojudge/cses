DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A *Prüfer code* of a tree on nodes `1, ..., n` is a sequence of `n - 2` integers built as follows: while at least three nodes remain, remove the leaf with the smallest label and append the label of its only neighbor to the code.

Given a Prüfer code, reconstruct the original tree.

**Input**

- The first line contains `n`.
- The second line contains `n - 2` integers: the Prüfer code. Every value is between `1` and `n`.

**Output**

Print `n - 1` lines describing the edges of the tree. Each line has two integers `a b` meaning there is an edge between nodes `a` and `b`. The edges may be printed in any order.

**Constraints:**

- 3 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n in the code
'''

HINTS = ['The degree of a node is 1 plus its number of occurrences in the code.',
         'Repeatedly take the smallest current leaf, connect it to the next code value, and remove it; a heap maintains the leaves.']

SAMPLES = [('5\n2 2 4\n', '1 2\n2 3\n2 4\n4 5\n')]


def gen(rng):
    def fmt(n, code):
        return f'{n}\n' + ' '.join(map(str, code)) + '\n'

    def random_code(n):
        return [rng.randint(1, n) for _ in range(n - 2)]

    return [
        fmt(3, [2]),
        fmt(5, [1, 2, 3]),
        fmt(10, [1] * 8),
        fmt(10, [10] * 8),
        fmt(1000, random_code(1000)),
        fmt(80000, random_code(80000)),
    ]
