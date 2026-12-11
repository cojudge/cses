DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` numbers and want to cut it into `n` pieces of one element each. In one move you take any current piece (a contiguous subarray) and cut it into two non-empty contiguous parts; the move costs the sum of the values in the piece being cut.

What is the minimum total cost?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the minimum total cost.

**Constraints:**

- 1 ≤ n ≤ 5000
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Interval DP: cost(i, j) = sum(i..j) + min over k of cost(i, k) + cost(k+1, j). That is O(n³) as written.',
         "Knuth's optimisation: the best split point is monotone, opt(i, j−1) ≤ opt(i, j) ≤ opt(i+1, j), which brings the total work down to O(n²)."]

SAMPLES = [('5\n2 7 3 2 5\n', '43\n')]


def fmt(x):
    return f'{len(x)}\n' + ' '.join(map(str, x)) + '\n'


def gen(rng):
    return [fmt([7]), fmt([1, 1]), fmt([1, 10**9, 1]), fmt([3, 3, 3, 3, 3, 3]),
            fmt([rng.randint(1, 10) for _ in range(9)]), fmt([rng.randint(1, 100) for _ in range(60)]),
            fmt([rng.randint(1, 10**9) for _ in range(500)]), fmt(list(range(1, 2001))),
            fmt([10**9] * 3000),
            fmt([rng.randint(1, 10**9) for _ in range(5000)])]
