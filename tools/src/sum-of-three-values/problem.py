DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers and a target value `x`. Find three elements at three different positions whose sum is exactly `x`, and print their positions (1-indexed, in any order).

If there are several answers, print any of them. If no such triple exists, print `IMPOSSIBLE`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `a[1], ..., a[n]`.

**Output**

Three integers: the positions of the chosen values, or `IMPOSSIBLE` if there is no solution.

**Constraints:**

- 1 ≤ n ≤ 5000
- 1 ≤ x, a[i] ≤ 10^9
'''

HINTS = ['Sort the values together with their positions. Fix the smallest element and look for the other two with two pointers.']

SAMPLES = [('4 8\n2 7 5 1\n', '1 3 4\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, x, hi):
        return f'{n} {x}\n{line(ints(rng, n, 1, hi))}\n'
    B = 10**9
    n = 5000
    a = ints(rng, n, 1, B // 3)
    x = a[17] + a[2501] + a[4999]
    tests = [
        '1 3\n3\n', '2 6\n3 3\n', '3 6\n2 2 2\n', '3 7\n2 2 2\n', '4 9\n3 3 3 5\n',
        f'3 {B}\n{B // 2} {B // 4} {B // 4}\n',
        case(8, 12, 8), case(30, 40, 20), case(300, 50, 40), case(300, 3 * 10**8, 10**9),
        f'{n} {x}\n{line(a)}\n',
    ]
    # impossible at full size: every value is a multiple of 3 and x is not
    tests.append(f'{n} 1000000000\n{line([3 * v for v in ints(rng, n, 1, 10**8)])}\n')
    tests.append(case(n, B, B))
    return tests
