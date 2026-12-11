DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A necklace consists of `n` pearls arranged in a circle, and each pearl has one of `m` colours. Two necklaces are the same if one can be rotated to look exactly like the other (reflections are not allowed).

Count the number of different necklaces.

**Input**

The only line contains `n` and `m`.

**Output**

Print the number of different necklaces modulo `10^9+7`.

**Constraints:**

- 1 ≤ n, m ≤ 10^6
'''

HINTS = ["Burnside's lemma: the number of necklaces is the average, over the n rotations, of the number of colourings that the rotation leaves unchanged.",
         'Rotation by i positions fixes m^gcd(i, n) colourings. Divide by n with a modular inverse.']

SAMPLES = [('4 3\n', '24\n')]


def gen(rng):
    return ['1 1\n', '1 1000000\n', '1000000 1\n', '6 2\n', '999983 2\n', '720720 999999\n',
            '1000000 1000000\n', f'{rng.randint(1, 10**6)} {rng.randint(1, 10**6)}\n', '12 5\n']
