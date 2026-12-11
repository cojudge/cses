DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Count the different `n × n` grids in which every cell is black or white, where two grids are considered the same if one can be rotated (by 90°, 180° or 270°) to look exactly like the other. Reflections are not allowed.

**Input**

The only line contains `n`.

**Output**

Print the number of different grids modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 10^9
'''

HINTS = ["Use Burnside's lemma over the four rotations: count the colourings each rotation leaves unchanged and average them.",
         'The identity fixes 2^(n²) grids, the 180° rotation 2^⌈n²/2⌉, and each quarter turn 2^⌈n²/4⌉. Exponents reach 10^18.']

SAMPLES = [('4\n', '16456\n')]


def gen(rng):
    return ['1\n', '2\n', '3\n', '5\n', '1000000000\n', '999999999\n', '123456789\n', f'{rng.randint(1, 10**9)}\n', '44721\n']
