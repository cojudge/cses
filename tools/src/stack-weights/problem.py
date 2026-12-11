DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` coins with distinct weights, where coin `i` is heavier than coin `i-1` (for `i > 1`), but the exact weights are unknown (only that they are positive and strictly increasing with the coin number). Coins are moved one by one onto two stacks (left and right), each coin moved exactly once, in the given order. After each move, determine whether the left stack is certainly heavier (`>`), the right stack is certainly heavier (`<`), or whether either outcome is possible consistent with the ordering (`?`).

**Input**

- The first line contains `n`.
- Then there are `n` lines, each with `c s`: move coin `c` to stack `s` (`1` = left, `2` = right). Each coin is moved exactly once.

**Output**

After each move, print one character on its own line: `>` if the left stack is certainly heavier, `<` if the right stack is certainly heavier, and `?` otherwise.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
'''

HINTS = ['Write the weight difference via gaps between consecutive coins: the left-minus-right difference is a positive combination of suffix count balances. Maintain those balances under prefix updates with a lazy segment tree storing min and max.']

SAMPLES = [('3\n2 1\n3 2\n1 1\n', '>\n<\n?\n')]


def gen(rng):
    def make(order, stacks):
        lines = [str(len(order))]
        lines += [f"{c} {s}" for c, s in zip(order, stacks)]
        return "\n".join(lines) + "\n"

    def random_moves(n):
        order = list(range(1, n + 1))
        rng.shuffle(order)
        return make(order, [rng.randint(1, 2) for _ in range(n)])

    tests = [
        make([1], [1]),
        make([1], [2]),
        make([2, 3, 1], [1, 2, 1]),
        make(list(range(1, 11)), [1] * 10),
        make(list(range(10, 0, -1)), [2] * 10),
        random_moves(100),
    ]
    # One large test.
    tests.append(random_moves(25000))
    return tests
