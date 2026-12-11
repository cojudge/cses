DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A *border* of a string is a proper prefix of the string that is also a suffix of it: it is shorter than the whole string, and the characters match at both ends. For example, the borders of `abcababcab` are `ab` and `abcab`, of lengths 2 and 5.

Find the lengths of all borders of the given string.

**Input**

- The only input line contains a string of length `n`, consisting of lowercase letters `a`–`z`.

**Output**

Print all border lengths in increasing order, separated by spaces. If there are no borders, print an empty line.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['The prefix function pi[n - 1] is the longest border length; every shorter border is a border of that prefix.',
         'Follow pi links from pi[n - 1] down to 0, collecting each length on the way.']

SAMPLES = [('abcababcab\n', '2 5\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    return [
        'a\n',
        'aaaa\n',
        'abababab\n',
        random_text(1000, 'ab'),
        random_text(10000, 'abc'),
        'abc' * 6667,
        'a' * 200000,
    ]
