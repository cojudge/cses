DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given an integer `n`. In one step you choose a digit that appears in the current number and subtract that digit's value from the number. Find the minimum number of steps needed to reach 0.

For example, 27 → 20 → 18 → 10 → 9 → 0 takes 5 steps.

**Input**

A single integer `n`.

**Output**

The minimum number of steps.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['Let steps[v] be the answer for v. From v you may move to v - d for each non-zero digit d of v, so steps[v] = 1 + min over those d.']

SAMPLES = [('27\n', '5\n')]


def gen(rng):
    return [f'{n}\n' for n in (1, 9, 10, 11, 99, 100, 101, 1000, 4097, 99999, 123456, 777777, 10**6, 999999)]
