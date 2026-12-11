DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a string of length `n` over the letters `a`–`z`. On each turn you may delete two adjacent equal characters. Count the number of sequences of deletions that remove the whole string, modulo `1\\,000\\,000\\,007`. Two sequences are different if at some turn a different pair of positions is deleted.

**Input**

- The only input line contains a string of length `n`.

**Output**

Print the number of deletion sequences that empty the string, modulo `1\\,000\\,000\\,007`. If none exist, print `0`.

**Constraints:**

- 1 ≤ n ≤ 500
'''

HINTS = ['The first character is deleted together with some later equal character; everything between them must be deleted before that deletion, while the part after them can be interleaved freely. Fill the DP over intervals by increasing length.']

SAMPLES = [('aabccb\n', '3\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    tests = [
        'a\n',
        'aa\n',
        'ab\n',
        'aaaa\n',
        'abab\n',
        'abba\n',
        'aabccb\n',
        random_text(20, 'ab'),
        random_text(40, 'abc'),
        random_text(200, 'abcd'),
    ]
    # One maximum-size test: all characters equal maximises the number
    # of candidate partners for every position.
    tests.append('a' * 500 + '\n')
    return tests
