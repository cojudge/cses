DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are given an array of `n` integers. In one operation, choose two numbers `a` and `b` currently in the array, remove both, and insert `|a - b|`. Perform exactly `n - 1` operations until one number remains. Find a sequence of operations leaving `0`, or determine that it is impossible.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x1, ..., xn`.

**Output**

If a solution exists, print `n - 1` lines, each with two integers `a b`: the numbers chosen in that operation (they must both be present in the current array). If there are several solutions, print any of them. If no solution exists, print only `-1`.

**Constraints:**

- 2 ≤ n ≤ 1000
- 1 ≤ xi ≤ 1000
'''

HINTS = ['The final value has the same parity as the total sum, and 0 is attainable exactly when the numbers can be signed (+/-) to sum to zero (subset-sum condition).',
         'Assign signs from a subset summing to half the total, then repeatedly merge piles of opposite signs (their signed sum) or equal signs (their signed difference), simulating the multiset.']

SAMPLES = [('5\n2 7 4 12 1\n', '2 12\n7 10\n4 1\n3 3\n')]


def gen(rng):
    def fmt(values):
        return f'{len(values)}\n' + ' '.join(map(str, values)) + '\n'

    def random_values(n, hi):
        return [rng.randint(1, hi) for _ in range(n)]

    return [
        fmt([5, 5]),
        fmt([1, 2]),
        fmt([1, 1, 2]),
        fmt([11, 19, 5, 11, 14, 7, 9, 4]),
        fmt([3, 1, 4, 1, 5, 9, 2, 6]),
        fmt([1000] * 4 + [1] * 996),
        fmt(random_values(1000, 1000)),
    ]
