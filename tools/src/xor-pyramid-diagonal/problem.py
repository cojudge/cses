DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A xor pyramid is built from a bottom row of `n` numbers. Every row above it is one number shorter, and each number in it equals the xor of the two numbers directly below it (its lower-left and lower-right neighbours). The top row contains a single number.

Given the bottom row, find the leftmost number of every row.

**Input**

- The first line contains `n`, the length of the bottom row.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`.

**Output**

`n` integers: the leftmost number of each row, starting with the bottom row and ending with the top.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ 10^9
'''

HINTS = [
    'The leftmost number of row j (counting the bottom row as 0) is the xor of a[i] (0-indexed) over all i with C(j, i) odd.',
    'C(j, i) is odd exactly when i is a bitwise subset of j, so you need a xor sum over subsets for every j: a sum-over-subsets transform.',
]

SAMPLES = [('8\n2 10 5 12 9 5 1 5\n', '2 8 7 1 11 4 15 9\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1\n7\n', '2\n1000000000 1\n', '3\n5 5 5\n', arr(rng, 9, 1, 20),
            arr(rng, 64, 1, 10**9), arr(rng, 1000, 1, 10**9), arr(rng, 3000, 1, 1000),
            arr(rng, 200000, 1, 1000)]
