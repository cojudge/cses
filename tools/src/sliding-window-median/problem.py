DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, find its median: the middle element after sorting. When `k` is even there are two middle elements, and the median is the smaller of them.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the median of each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Keep the window split into a lower half and an upper half (two multisets) whose sizes differ by at most one; the median is the largest element of the lower half.', 'Alternatively compress the values and find the ⌈k/2⌉-th smallest with a Fenwick tree.']

SAMPLES = [('8 3\n2 4 3 5 8 1 2 1\n', '3 4 5 5 2 1\n')]


def arr(k, vals):
    return f"{len(vals)} {k}\n" + " ".join(map(str, vals)) + "\n"


def gen(rng):
    R = lambda n, lo, hi: [rng.randint(lo, hi) for _ in range(n)]
    tests = [arr(1, [7]), arr(1, R(6, 1, 1000000000)), arr(5, R(5, 1, 1 + 3)), arr(4, [1] * 9)]
    tests += [arr(3, R(10, 1, 1 + 5)), arr(4, R(12, 1, 1000000000)), arr(37, R(1000, 1, 1 + 30)),
              arr(250, R(3000, 1, 1000)), arr(1000, R(5000, 1, 1 + 2000))]
    tests += [arr(2, [5, 1, 5, 1, 9, 9, 2])]
    tests.append(arr(100000, R(200000, 1, 1000)))
    return tests

