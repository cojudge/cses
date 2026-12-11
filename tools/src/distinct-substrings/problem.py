DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Count the number of distinct substrings (non-empty contiguous pieces) of a given string.

**Input**

The only line contains a string of length `n` consisting of letters `a`–`z`.

**Output**

Print the number of distinct substrings.

**Constraints:**

- 1 ≤ n ≤ 10^5
'''

HINTS = ['Every substring is a prefix of some suffix. In the suffix array, the prefixes of a suffix that are new are those longer than its LCP with the previous suffix.',
         'Answer = n(n+1)/2 − Σ LCP. It exceeds 32 bits for large n.']

SAMPLES = [('abaa\n', '8\n')]


def rs(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def gen(rng):
    return ['a\n', 'aaaaaaaaaa\n', 'abcdefghijklmnopqrstuvwxyz\n', rs(rng, 30, 'ab') + '\n', rs(rng, 3000, 'abc') + '\n',
            'ab' * 25000 + '\n', 'a' * 100000 + '\n', rs(rng, 100000, 'abcdefghijklmnopqrstuvwxyz') + '\n',
            rs(rng, 100000, 'ab') + '\n']
