DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
An array contains every number from `1` to `n` exactly once. You collect the numbers in increasing order. In one round you scan the array from left to right and pick up as many numbers as you can in order, starting from the smallest number not collected yet: whenever you meet the number you need next, you take it and move on to the following one.

For every `k = 1, 2, ..., n`, count the arrays (permutations of `1..n`) that need exactly `k` rounds.

**Input**

A single line with the integer `n`.

**Output**

`n` lines: for each `k = 1, 2, ..., n`, the number of arrays needing exactly `k` rounds, modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 5000
'''

HINTS = [
    'A new round starts exactly when the position of x + 1 is to the left of the position of x.',
    'So you count permutations by their number of descents (applied to the inverse permutation): these are the Eulerian numbers, which satisfy a simple recurrence obtained by inserting the value n.',
]

SAMPLES = [('3\n', '1\n4\n1\n')]


def gen(rng):
    return [f'{n}\n' for n in [1, 2, 4, 5, 8, 10, 100, 777, rng.randint(1000, 3000), 5000]]
