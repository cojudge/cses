DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A *subsequence* of a bit string is obtained by deleting some characters without changing the order of the rest. The empty subsequence is not counted. Find a shortest bit string (over the alphabet `{0, 1}`) that has exactly `n` distinct subsequences.

**Input**

- The only input line contains `n`.

**Output**

Print one bit string attaining exactly `n` distinct subsequences with minimum possible length. Any valid optimal string may be printed.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['Appending a character copies the subsequence count (every old subsequence plus the new one extended by it), except duplicates already created by earlier occurrences of the same character.',
         'Building greedily from the most frequent-symbol side keeps each append maximally productive; stop when the count would reach or pass n and adjust the tail.']

SAMPLES = [('6\n', '101\n')]


def gen(rng):
    return [
        '1\n',
        '2\n',
        '3\n',
        '6\n',
        '100\n',
        '999983\n',
        '1000000\n',
    ]
