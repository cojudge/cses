DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, find for every position the nearest position to its left that holds a strictly smaller value. If there is none, the answer for that position is `0`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

`n` integers: for each position `i`, the (1-indexed) position of the closest element to the left that is smaller than `x[i]`, or `0` if no such element exists.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Keep a stack of candidates with increasing values. Pop every element that is not smaller than the current one; the top is the answer.']

SAMPLES = [('8\n2 5 1 4 8 3 2 5\n', '0 1 0 3 4 3 3 7\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    return [
        '1\n3\n', '4\n5 5 5 5\n', '5\n1 2 3 4 5\n', '5\n5 4 3 2 1\n',
        f'10\n{line(ints(rng, 10, 1, 5))}\n', f'100\n{line(ints(rng, 100, 1, 30))}\n',
        f'5000\n{line(ints(rng, 5000, 1, 10**9))}\n',
        f'5000\n{line(range(1, 5001))}\n', f'150000\n{line(range(150000, 0, -1))}\n',
    ]
