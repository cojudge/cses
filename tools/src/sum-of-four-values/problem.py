DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers and a target value `x`. Find four elements at four different positions whose sum is exactly `x`, and print their positions (1-indexed, in any order).

If there are several answers, print any of them. If no such quadruple exists, print `IMPOSSIBLE`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `a[1], ..., a[n]`.

**Output**

Four integers: the positions of the chosen values, or `IMPOSSIBLE` if there is no solution.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ x, a[i] ≤ 10^9
'''

HINTS = ['Store sums of pairs (i, j) in a hash map. When processing a new pair, look for a stored pair with the complementary sum whose indices are all smaller and different.']

SAMPLES = [('8 15\n3 2 5 8 1 3 2 3\n', '2 4 6 7\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, x, hi):
        return f'{n} {x}\n{line(ints(rng, n, 1, hi))}\n'
    B = 10**9
    n = 1000
    a = ints(rng, n, 1, B // 4)
    x = a[3] + a[400] + a[777] + a[999]
    return [
        '1 4\n4\n', '3 12\n3 3 3\n', '4 8\n2 2 2 2\n', '4 9\n2 2 2 2\n', '5 8\n4 2 2 2 2\n',
        '5 10\n5 5 1 1 5\n', '6 4\n1 1 1 1 1 1\n',
        case(10, 20, 10), case(40, 60, 20), case(200, 100, 30), case(500, 2000, 1000),
        f'{n} {x}\n{line(a)}\n',
        f'{n} 1000000000\n{line([4 * v for v in ints(rng, n, 1, 10**8)])}\n',
        case(n, 2 * 10**9 // 2, B),
    ]
