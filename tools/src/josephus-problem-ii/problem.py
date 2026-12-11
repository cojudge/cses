DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
`n` children numbered `1` to `n` stand in a circle in this order. Starting just after the last removed child (initially at child `1`), repeatedly skip `k` children and remove the next one, going around the circle (it closes up as children leave) until nobody is left. For `k = 0` the children are removed in the order `1, 2, ..., n`.

Print the numbers of the children in the order in which they are removed.

**Input**

A single line with `n` and `k`.

**Output**

`n` integers: the removal order.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ k ≤ 10^9
'''

HINTS = ['If `m` children remain and the current start is index `i` (0-based among the remaining ones), the next removed index is `(i + k) mod m`. Find the j-th remaining child with a Fenwick or segment tree.']

SAMPLES = [('7 2\n', '3 6 2 7 5 1 4\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 500000
    return [
        '1 0\n', '1 1000000000\n', '5 0\n', '7 1\n', '10 3\n', '10 1000000000\n',
        '100 7\n', '1000 999\n', '1000 123456789\n', '10000 50000\n',
        f'{n} 777777\n',
    ]
