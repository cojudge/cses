DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A *rotation* of a string is obtained by repeatedly moving the first character to the end, any number of times. For example, the rotations of `acab` are `acab`, `caba`, `abac`, and `baca`.

Determine the lexicographically smallest rotation of the given string: the rotation that comes first in dictionary order.

**Input**

- The only input line contains a string of length `n`, consisting of lowercase letters `a`–`z`.

**Output**

Print the lexicographically minimal rotation.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ["Booth's algorithm races two candidate starting positions against each other and discards whole blocks of losing rotations at once.",
         'Comparing all rotations directly is quadratic; the winner can be found in one linear pass over the doubled string.']

SAMPLES = [('acab\n', 'abac\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    return [
        'a\n',
        'aaaa\n',
        'cba\n',
        'ababab\n',
        'zyxwvutsrqponmlkjihgfedcba\n',
        random_text(1000, 'ab'),
        random_text(10000, 'abc'),
        'b' * 999999 + 'a\n',
    ]
