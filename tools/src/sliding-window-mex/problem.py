DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, find its mex: the smallest non-negative integer that does not occur in the window. For example, the mex of `[3, 1, 4, 3, 0, 5]` is `2`.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the mex of each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 0 ≤ x[i] ≤ 10^9
'''

HINTS = ['The mex of a window of k elements is at most k, so larger values can be ignored.', 'Keep counts of the values 0..k and a structure of the missing ones (a heap with lazy deletion or a sorted set); the answer is the smallest missing value.']

SAMPLES = [('8 3\n1 2 1 0 5 1 1 0\n', '0 3 2 2 0 2\n')]


def arr(k, vals):
    return f"{len(vals)} {k}\n" + " ".join(map(str, vals)) + "\n"


def gen(rng):
    R = lambda n, lo, hi: [rng.randint(lo, hi) for _ in range(n)]
    tests = [arr(1, [7]), arr(1, R(6, 0, 1000000000)), arr(5, R(5, 0, 0 + 3)), arr(4, [0] * 9)]
    tests += [arr(3, R(10, 0, 0 + 5)), arr(4, R(12, 0, 1000000000)), arr(37, R(1000, 0, 0 + 30)),
              arr(250, R(1500, 0, 1000)), arr(500, R(2000, 0, 0 + 2000))]
    tests += [arr(5, [4, 3, 2, 1, 0]), arr(3, [0, 1, 2, 0, 1, 2, 0, 3]), arr(1000, [i % 1000 for i in range(5000)]), arr(4000, [i % 4000 for i in range(8000)])]
    tests.append(arr(100000, [rng.randint(0, 1000) for _ in range(200000)]))
    return tests

