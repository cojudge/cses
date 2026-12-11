DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a text string and a pattern string, both consisting of lowercase letters `a`–`z`. Count how many starting positions in the text are occupied by an occurrence of the pattern. Occurrences may overlap: for example, the pattern `aa` occurs at four starting positions in `aaaaa`.

**Input**

- The first line contains the text string, of length `n`.
- The second line contains the pattern string, of length `m`.

**Output**

Print one integer: the number of occurrences of the pattern in the text.

**Constraints:**

- 1 ≤ n, m ≤ 10^6
'''

HINTS = ['The prefix function of the pattern records, for every prefix, its longest proper border, so a mismatch never makes you restart the scan.',
         'After a full match, fall back through the prefix function so overlapping occurrences are still counted.']

SAMPLES = [('saippuakauppias\npp\n', '2\n')]


def gen(rng):
    def fmt(text, pattern):
        return f'{text}\n{pattern}\n'

    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    planted_n = 50000
    planted_text = list(random_text(planted_n, 'abc'))
    start = rng.randrange(planted_n - 200)
    planted_pattern = ''.join(planted_text[start:start + 100])

    return [
        fmt('a', 'a'),
        fmt('aaaaa', 'aa'),
        fmt('abcdef', 'gh'),
        fmt('ab', 'abc'),
        fmt(random_text(1000, 'ab'), random_text(10, 'ab')),
        fmt(planted_text if isinstance(planted_text, str) else ''.join(planted_text), planted_pattern),
        fmt('a' * 1000000, 'a' * 500000 + 'b'),
    ]
