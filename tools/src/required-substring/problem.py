DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Given a pattern of length `m` over the uppercase letters `A`–`Z`, count how many strings of length `n` over the same alphabet contain the pattern as a substring at least once. A string of length `n` shorter than the pattern can never contain it.

**Input**

- The first line contains `n`, the length of the strings to count.
- The second line contains the pattern, of length `m`.

**Output**

Print the count modulo `1000000007`.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ m ≤ 100
'''

HINTS = ['Count the complementary strings that avoid the pattern, then subtract from all 26^n strings.',
         'Track the length of the longest pattern prefix that is a suffix of the string built so far (a KMP automaton with 26 transitions per state).']

SAMPLES = [('6\nABCDB\n', '52\n')]


def gen(rng):
    def fmt(n, pattern):
        return f'{n}\n{pattern}\n'

    def random_pattern(m):
        return ''.join(rng.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=m))

    return [
        fmt(1, 'A'),
        fmt(3, 'ABCDE'),
        fmt(5, 'AAAAA'),
        fmt(10, 'ABABAB'),
        fmt(100, 'AAAA'),
        fmt(200, random_pattern(20)),
        fmt(1000, random_pattern(100)),
    ]
