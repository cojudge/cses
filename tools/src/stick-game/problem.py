DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Consider a subtraction game on a heap of sticks: on a move, a player removes exactly `p` sticks for some allowed move size `p` from the set `P`, and the two players alternate. The player who removes the last stick wins. For each heap size `s = 1, 2, ..., n`, determine whether the player to move wins (`W`) or loses (`L`) under optimal play.

**Input**

- The first line contains integers `n` and `k`: the largest heap size to classify and the number of allowed moves.
- The second line contains `k` distinct integers `p[1], ..., p[k]`, the allowed removals. One of them is `1`.

**Output**

A string of `n` characters: the `s`-th character is `W` if heap size `s` is winning for the player to move, and `L` otherwise.

**Constraints:**

- 1 ≤ n ≤ 10^6
- 1 ≤ k ≤ 100
- 1 ≤ p[i] ≤ n
- all `p[i]` are distinct, and one of them equals `1`
'''

HINTS = ['A heap of size 0 is losing. Work upward: size s is winning exactly when some allowed removal p ≤ s leaves a losing heap.']

SAMPLES = [('10 3\n1 3 4\n', 'WLWWWWLWLW\n')]


def gen(rng):
    tests = [
        '1 1\n1\n',
        '10 1\n1\n',
        '20 2\n1 20\n',
        '100 3\n1 3 4\n',
        '1000 10\n1 2 3 4 5 6 7 8 9 10\n',
    ]
    moves = [1] + sorted(rng.sample(range(2, 50001), 99))
    tests.append(f'50000 {len(moves)}\n' + ' '.join(map(str, moves)) + '\n')
    # One maximum-size test: n = 10^6 with k = 100 moves.
    moves = [1, 1000000] + rng.sample(range(2, 1000000), 98)
    moves.sort()
    tests.append(f'1000000 {len(moves)}\n' + ' '.join(map(str, moves)) + '\n')
    return tests
