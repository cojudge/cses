DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Count the distinct rearrangements of the characters of the given string (letters `a`–`z`, repetitions allowed) in which no two adjacent characters are the same, modulo `1\\,000\\,000\\,007`. Rearrangements that differ only by swapping equal letters are the same.

**Input**

- The only input line contains a string of length `n` over `a`–`z`.

**Output**

Print the number of rearrangements with no equal neighbours, modulo `1\\,000\\,000\\,007` (zero if none exist).

**Constraints:**

- 1 ≤ n ≤ 5000
'''

HINTS = ['Inclusion-exclusion over merges of equal letters: gluing j of the c copies of a letter into c-j blocks can be done in C(c-1, j) ways. DP over the total number of merges across letters.']

SAMPLES = [('aabc\n', '6\n')]


def gen(rng):
    def from_counts(counts):
        return ''.join(chr(97 + i) * c for i, c in enumerate(counts) if c) + '\n'

    tests = [
        'a\n',
        'aa\n',
        'ab\n',
        'aabb\n',
        'aabc\n',
        'aaab\n',
        'aaabb\n',
        'abcdefghijklmnopqrstuvwxyz\n',
    ]
    for _ in range(2):
        alphabet = 'abcd' if _ == 0 else 'abcdefghijklmnopqrstuvwxyz'
        tests.append(''.join(rng.choices(alphabet, k=100)) + '\n')
    # One maximum-size test: n = 5000 with all 26 letters present.
    tests.append(''.join(rng.choices('abcdefghijklmnopqrstuvwxyz', k=5000)) + '\n')
    return tests
