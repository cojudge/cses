DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
For a string of length `n` and every length `L = 1, 2, ..., n`, count how many distinct substrings of length `L` the string has.

**Input**

The only line contains a string of length `n` consisting of letters `a`–`z`.

**Output**

Print `n` integers: the number of distinct substrings of length `1, 2, ..., n`.

**Constraints:**

- 1 ≤ n ≤ 10^5
'''

HINTS = ['In suffix array order, suffix sa[i] contributes one new distinct substring of every length from lcp[i] + 1 to n − sa[i].',
         'Add +1 on these length ranges with a difference array and take prefix sums.']

SAMPLES = [('abab\n', '2 2 2 1\n')]


def rs(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def gen(rng):
    return ['a\n', 'aaaaaaaaaa\n', 'abcdefghijklmnopqrstuvwxyz\n', rs(rng, 30, 'ab') + '\n', rs(rng, 3000, 'abc') + '\n',
            'ab' * 10000 + '\n', 'a' * 20000 + '\n', rs(rng, 15000, 'abcdefghijklmnopqrstuvwxyz') + '\n',
            rs(rng, 15000, 'ab') + '\n']
