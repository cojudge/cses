DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array that contains each integer from `1` to `n` exactly once. You want to collect the numbers in the order `1, 2, ..., n`.

In one round you walk through the array from left to right, and whenever you meet the number you need next you pick it up. Find how many rounds are needed to collect all the numbers.

**Input**

- The first line contains `n`.
- The second line contains `n` integers: the array, a permutation of `1..n`.

**Output**

One integer: the number of rounds.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
'''

HINTS = ['A new round is needed exactly when number k+1 appears to the left of number k. Look at the positions of consecutive values.']

SAMPLES = [('5\n4 2 1 5 3\n', '3\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def perm(n):
        p = list(range(1, n + 1))
        rng.shuffle(p)
        return p
    def case(p):
        return f'{len(p)}\n{line(p)}\n'
    n = 30000
    return [
        '1\n1\n', '2\n1 2\n', '2\n2 1\n', case(list(range(1, 9))), case(list(range(8, 0, -1))),
        case(perm(7)), case(perm(50)), case(perm(1000)), case(perm(5000)),
        case(list(range(5000, 0, -1))), case(perm(150000)),
    ]
