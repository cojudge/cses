DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
Construct a bit string of minimum length that contains every bit string of length `n` as a substring (a contiguous block).

For example, for `n = 2` the string `00110` works: its substrings of length 2 are `00`, `01`, `11` and `10`.

**Input**

The only line contains `n`.

**Output**

Print a shortest bit string that contains all `2^n` bit strings of length `n`. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 15
'''

HINTS = ['The optimal length is 2^n + n − 1: every new character must create a new substring.',
         'Take the (n−1)-bit strings as nodes and each n-bit string as an edge; an Euler circuit of this graph spells the answer.']

SAMPLES = [('2\n', '00110\n')]


def gen(rng):
    return [f'{n}\n' for n in (1, 3, 4, 7, 10, 13, 14, 15)]
