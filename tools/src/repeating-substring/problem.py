DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A repeating substring is a substring that occurs at two or more different positions of the string (the occurrences may overlap). Find a longest repeating substring.

**Input**

The only line contains a string of length `n` consisting of letters `a`–`z`.

**Output**

Print a longest repeating substring. If there are several, print any of them. If no substring repeats, print `-1`.

**Constraints:**

- 1 ≤ n ≤ 10^5
'''

HINTS = ['A substring occurs twice iff it is a common prefix of two different suffixes.',
         'The longest such prefix is the maximum value of the LCP array of the suffix array.']

SAMPLES = [('cabababc\n', 'abab\n')]


def rs(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def gen(rng):
    return ['a\n', 'aa\n', 'abc\n', 'abcdefghijklmnopqrstuvwxyz\n', rs(rng, 30, 'ab') + '\n', rs(rng, 3000, 'abc') + '\n',
            'a' * 100000 + '\n', rs(rng, 100000, 'abcdefghijklmnopqrstuvwxyz') + '\n',
            (lambda t: t[:50000] + 'q' + t[20000:70000])(rs(rng, 100000, 'ab')) + '\n']
