DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Two players play a game on a list of `n` integers. They alternate turns, starting with player 1. On a turn the player removes either the first or the last number of the list and adds it to their own score. The game ends when the list is empty. Both players play optimally, each trying to maximize their own total.

Find the maximum score player 1 can guarantee.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Player 1's score under optimal play.

**Constraints:**

- 1 ≤ n ≤ 5000
- -10^9 ≤ x[i] ≤ 10^9
'''

HINTS = ['Let f[l][r] be the best (current player minus opponent) score difference on the sublist l..r. Then the player takes either end and the roles swap.']

SAMPLES = [('4\n4 5 1 3\n', '8\n')]


def gen(rng):
    def case(n, lo, hi):
        return f'{n}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'
    return [
        '1\n5\n', '1\n-5\n', '2\n3 9\n', '3\n-1 -2 -3\n', '4\n1000000000 -1000000000 1000000000 -1000000000\n',
        case(10, -10, 10), case(100, -1000, 1000), case(500, 1, 1000), case(1000, -1000, 1000),
        case(2000, -1000, 1000),
        '2000\n' + ' '.join(['1000000000'] * 2000) + '\n',
    ]
