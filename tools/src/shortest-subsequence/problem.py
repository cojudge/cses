DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a DNA sequence over the letters `A`, `C`, `G`, `T`. Find a shortest possible string over the same alphabet that is **not** a subsequence of the given sequence. If several shortest answers exist, print any of them.

**Input**

- The only input line contains a DNA sequence of length `n`.

**Output**

Print a shortest DNA sequence that is not a subsequence of the given one.

**Constraints:**

- 1 ≤ n ≤ 10^6
- every character is one of `A`, `C`, `G`, `T`
'''

HINTS = ['Scan the sequence in rounds: each round ends when all four letters have appeared. Append the letter that completed the round; a missing letter in the final partial round finishes the answer.']

SAMPLES = [('ACGTACGT\n', 'AAA\n')]


def gen(rng):
    def random_dna(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n)) + '\n'

    tests = [
        'A\n',
        'ACGT\n',
        'ACGTACGT\n',
        'AAAAAAAAAAAAAAAAAAAA\n',
        'ACACACACAC\n',
        random_dna(1000, 'ACGT'),
        random_dna(10000, 'ACG'),
        random_dna(200000, 'ACGT'),
    ]
    # One maximum-size test: a repeating pattern (many rounds).
    tests.append('ACGT' * 250000 + '\n')
    return tests
