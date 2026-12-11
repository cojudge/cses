DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a string `s` over `a`–`z`, call a substring *special* if every character that appears in the whole string `s` occurs the same number of times in the substring (and at least once). Count the special substrings (by position).

**Input**

- The only input line contains a string of length `n`.

**Output**

Print the number of special substrings.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- every character is one of `a`–`z`
'''

HINTS = ['For prefixes, track differences between character counts and a fixed reference character. A substring is special exactly when its two endpoint difference vectors agree and its length is a multiple of the number of distinct characters.']

SAMPLES = [('abccabab\n', '5\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n)) + '\n'

    tests = [
        'a\n',
        'abc\n',
        'aabb\n',
        'abccabab\n',
        'aaaaa\n',
        random_text(1000, 'abc'),
        random_text(10000, 'abcdefghij'),
    ]
    # One maximum-size test over a two-letter alphabet.
    tests.append('ab' * 100000 + '\n')
    return tests
