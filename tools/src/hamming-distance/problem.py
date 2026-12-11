DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
The Hamming distance between two bit strings of equal length is the number of positions at which they differ. You are given `n` bit strings, each of length `k`. Find the minimum Hamming distance over all pairs of strings. Strings may repeat; identical strings give distance `0`.

**Input**

- The first line contains `n` and `k`.
- Each of the next `n` lines contains one bit string of length `k`, consisting of characters `0` and `1`.

**Output**

Print the minimum Hamming distance between any two of the strings.

**Constraints:**

- 2 ≤ n ≤ 2·10^4
- 1 ≤ k ≤ 30
'''

HINTS = ['Encode each string as a 30-bit integer; the distance is the popcount of the xor.',
         'Rule out distance 0 by sorting, and distance 1 by flipping each bit in turn and looking the result up in a hash set.']

SAMPLES = [('5 6\n110111\n001000\n100001\n101000\n101110\n', '1\n')]


def gen(rng):
    def fmt(strings):
        k = len(strings[0]) if strings else 0
        return f'{len(strings)} {k}\n' + ''.join(s + '\n' for s in strings)

    def random_strings(count, k):
        return [''.join(rng.choices('01', k=k)) for _ in range(count)]

    counting = [format(i, '030b') for i in range(20000)]

    return [
        fmt(['101', '101']),
        fmt(['000', '111']),
        fmt(['000', '001', '111']),
        fmt(random_strings(100, 30)),
        fmt(random_strings(1000, 30)),
        fmt(counting),
        fmt(random_strings(6000, 30)),
    ]
