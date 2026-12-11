DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, count how many distinct values it contains.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the number of distinct values in each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Keep a count for each value in the window; the answer changes only when a count goes from 0 to 1 or from 1 to 0.']

SAMPLES = [('8 3\n1 2 3 2 5 2 2 2\n', '3 2 3 2 2 1\n')]


def arr(k, vals):
    return f"{len(vals)} {k}\n" + " ".join(map(str, vals)) + "\n"


def gen(rng):
    R = lambda n, lo, hi: [rng.randint(lo, hi) for _ in range(n)]
    tests = [arr(1, [7]), arr(1, R(6, 1, 1000000000)), arr(5, R(5, 1, 1 + 3)), arr(4, [1] * 9)]
    tests += [arr(3, R(10, 1, 1 + 5)), arr(4, R(12, 1, 1000000000)), arr(37, R(1000, 1, 1 + 30)),
              arr(250, R(3000, 1, 1000)), arr(1000, R(5000, 1, 1 + 2000))]
    tests.append(arr(50000, R(100000, 1, 100)))
    return tests

