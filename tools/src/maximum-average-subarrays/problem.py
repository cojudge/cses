DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array `x1, ..., xn` of positive integers. For each index `i`, consider all subarrays ending at `i` (starting anywhere from `1` to `i`). Among them choose one with maximum average; if several have the same maximum average, choose the longest. Print, for each `i`, the length of the chosen subarray.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x1, ..., xn`.

**Output**

Print `n` integers: the lengths of the chosen subarrays for `i = 1, ..., n`, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ xi ≤ 10^6
'''

HINTS = ['With prefix sums P, the average of subarray (j+1..i) is (P[i]-P[j])/(i-j): for fixed i we need the point (j, P[j]) minimizing the slope to (i, P[i]).',
         'Maintain the lower convex hull of prefix points; slopes to the query point move monotonically, pop from the front, and compare candidates by cross-multiplication to get the longest maximizer exactly.']

SAMPLES = [('7\n1 6 4 6 2 5 5\n', '1 1 2 1 4 1 2\n')]


def gen(rng):
    def fmt(values):
        return f'{len(values)}\n' + ' '.join(map(str, values)) + '\n'

    def random_values(n, hi):
        return [rng.randint(1, hi) for _ in range(n)]

    return [
        fmt([5]),
        fmt([1, 2, 3, 4, 5]),
        fmt([5, 4, 3, 2, 1]),
        fmt([7] * 1000),
        fmt(random_values(1000, 1000000)),
        fmt(random_values(50000, 1000)),
        fmt([1000] * 10000 + [1] * 10000),
    ]
