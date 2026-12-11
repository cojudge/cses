DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given `n`, construct two permutations `a` and `b` of `1, 2, ..., n` such that `a[i] + b[i]` is a prime number for every `i = 1, 2, ..., n`.

**Input**

A single line with the integer `n`.

**Output**

Print `a` on the first line and `b` on the second line, or print `IMPOSSIBLE` if there is no solution. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^5
'''

HINTS = [
    'Take a as the identity permutation. If p is a prime with n < p ≤ 2n, the numbers p−n, ..., n can be paired with each other as i and p−i.',
    'That leaves the numbers 1, ..., p−n−1, a smaller instance of the same problem.',
]

SAMPLES = [('5\n', '2 1 3 5 4\n5 1 4 2 3\n')]


def gen(rng):
    return [f'{n}\n' for n in [1, 2, 3, 4, 6, 10, 97, 1000, rng.randint(2, 5000), 25000]]
