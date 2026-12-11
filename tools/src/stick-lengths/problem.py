DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` sticks with lengths `p[1], ..., p[n]`. You may lengthen or shorten any stick, and changing a stick's length by `d` costs `d`. Find the minimum total cost needed to make all sticks the same length.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `p[1], ..., p[n]`.

**Output**

One integer: the minimum total cost.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ p[i] ≤ 10^9
'''

HINTS = ['The total distance to a chosen length is minimised at the median of the lengths.']

SAMPLES = [('5\n2 3 1 5 2\n', '5\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    B = 10**9
    n = 30000
    return [
        '1\n5\n', '2\n1 1000000000\n', '4\n3 3 3 3\n', '6\n1 2 3 4 5 6\n',
        f'9\n{line(ints(rng, 9, 1, 30))}\n', f'1001\n{line(ints(rng, 1001, 1, 10**4))}\n',
        f'{n}\n{line([1] * (n // 2) + [B] * (n // 2))}\n',
        f'100000\n{line(ints(rng, 100000, 1, 10**6))}\n',
    ]
