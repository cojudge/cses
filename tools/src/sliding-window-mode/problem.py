DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, find its mode: the value that occurs most often in the window. If several values are tied, the mode is the smallest of them.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the mode of each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Keep the frequency of every value in the window.', 'Group values by frequency (for each frequency a sorted set of values), or use a segment tree over compressed values that returns the most frequent, smallest value.']

SAMPLES = [('8 3\n1 2 3 2 5 2 4 4\n', '1 2 2 2 2 4\n')]


def arr(k, vals):
    return f"{len(vals)} {k}\n" + " ".join(map(str, vals)) + "\n"


def gen(rng):
    R = lambda n, lo, hi: [rng.randint(lo, hi) for _ in range(n)]
    tests = [arr(1, [7]), arr(1, R(6, 1, 1000000000)), arr(5, R(5, 1, 1 + 3)), arr(4, [1] * 9)]
    tests += [arr(3, R(10, 1, 1 + 5)), arr(4, R(12, 1, 1000000000)), arr(37, R(1000, 1, 1 + 30)),
              arr(250, R(3000, 1, 1000)), arr(1000, R(5000, 1, 1 + 2000))]
    tests += [arr(4, [9, 9, 3, 3, 1, 1, 9, 3])]
    tests.append(arr(10000, R(20000, 1, 100)))
    return tests

