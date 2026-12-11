DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Count the ways to split the numbers 1, 2, ..., n into two sets with equal sums. The two sets are unordered: swapping them gives the same split. For n = 7 there are four splits, for example {1, 3, 4, 6} and {2, 5, 7}.

Print the count modulo 10^9+7.

**Input**

A single integer `n`.

**Output**

The number of splits modulo 10^9+7 (0 if no split exists).

**Constraints:**

- 1 ≤ n ≤ 500
'''

HINTS = ['If n(n+1)/2 is odd the answer is 0. Otherwise count subsets of {1..n} with sum n(n+1)/4, and treat the two sets as unordered.']

SAMPLES = [('7\n', '4\n')]


def gen(rng):
    return [f'{n}\n' for n in (1, 2, 3, 4, 8, 11, 12, 20, 63, 100, 255, 256, 499, 500)]
