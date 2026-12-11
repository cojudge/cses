DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A die shows a number from 1 to 6 on each throw. Count the sequences of one or more throws whose results add up to exactly `n`. Different orders count as different sequences (for example, 1+2 and 2+1 are two ways).

Print the count modulo 10^9+7.

**Input**

A single integer `n`.

**Output**

The number of sequences modulo 10^9+7.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['Let ways[s] be the number of sequences summing to s. The last throw is one of 1..6, so ways[s] depends on the six previous values.']

SAMPLES = [('3\n', '4\n')]


def gen(rng):
    return [f'{n}\n' for n in (1, 2, 6, 7, 8, 20, 100, 999, 54321, 500000, 10**6)]
