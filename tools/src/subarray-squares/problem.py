DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` positive integers. Divide the array into exactly `k` contiguous subarrays (every element belongs to exactly one subarray, order preserved). The cost of a subarray is the square of the sum of its values. Find the minimum possible total cost over all such divisions.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x1, ..., xn`.

**Output**

Print the minimum total cost.

**Constraints:**

- 1 ≤ k ≤ n ≤ 3000
- 1 ≤ xi ≤ 10^5
'''

HINTS = ['With prefix sums S, DP over the last cut expands as (S[i] - S[j])^2 = S[i]^2 + (DP[j] + S[j]^2 - 2·S[j]·S[i]).',
         'For fixed i this is a minimum of lines in S[i] whose slopes (-2·S[j]) decrease and queries (S[i]) increase, so a monotone convex hull trick gives O(k·n).']

SAMPLES = [('8 3\n2 3 1 2 2 3 4 1\n', '110\n')]


def gen(rng):
    def fmt(x, values, k):
        return f'{len(values)} {k}\n' + ' '.join(map(str, values)) + '\n'

    def random_values(n, hi):
        return [rng.randint(1, hi) for _ in range(n)]

    return [
        fmt(1, [7], 1),
        fmt(5, [3, 1, 4, 1, 5], 5),
        fmt(5, [3, 1, 4, 1, 5], 1),
        fmt(100, random_values(100, 1000), 10),
        fmt(1000, random_values(1000, 100000), 500),
        fmt(3000, random_values(3000, 1000), 3000),
    ]
