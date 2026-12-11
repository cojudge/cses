DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
Given a string of length `n` consisting of lowercase letters `a`–`z`, find its longest palindromic substring: a contiguous piece of the string that reads the same forwards and backwards, and whose length no palindromic substring can beat. For example, the longest palindromic substring of `aybabtu` is `bab`.

**Input**

- The only input line contains a string of length `n`.

**Output**

Print the longest palindromic substring. If there are several solutions, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ["Manacher's algorithm reuses palindrome radii inside already-covered ranges, giving every radius in linear time instead of expanding from scratch.",
         'Handle odd- and even-length palindromes separately (centres at characters and between characters).']

SAMPLES = [('aybabtu\n', 'bab\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    return [
        'a\n',
        'ab\n',
        'abba\n',
        'aaaaabbbbb\n',
        'abcddcbaXYZ'.lower() + '\n',
        random_text(1000, 'ab'),
        random_text(10000, 'abc'),
        'a' * 1000000 + '\n',
    ]
