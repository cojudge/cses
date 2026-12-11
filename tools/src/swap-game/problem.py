DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A `3 x 3` grid contains the numbers `1, ..., 9` in some order. In one move you may swap the numbers in two side-adjacent squares (sharing a horizontal or vertical side). What is the minimum number of moves needed to reach the sorted grid with rows `1 2 3`, `4 5 6`, `7 8 9`?

**Input**

- Three lines, each with three integers: the initial grid.

**Output**

Print the minimum number of moves.

**Constraints:**

- the input is a permutation of `1, ..., 9`
'''

HINTS = ['There are only 9! = 362880 states. Breadth-first search from the sorted grid over adjacent swaps, indexing permutations by their factorial rank, precomputes every answer.']

SAMPLES = [('2 1 3\n7 5 9\n8 4 6\n', '4\n')]


def gen(rng):
    def fmt(perm):
        rows = [' '.join(str(perm[r * 3 + c]) for c in range(3)) for r in range(3)]
        return "\n".join(rows) + "\n"

    tests = [
        fmt([1, 2, 3, 4, 5, 6, 7, 8, 9]),
        fmt([2, 1, 3, 4, 5, 6, 7, 8, 9]),
        fmt([2, 1, 3, 7, 5, 9, 8, 4, 6]),
        fmt([9, 8, 7, 6, 5, 4, 3, 2, 1]),
    ]
    for _ in range(6):
        perm = list(range(1, 10))
        rng.shuffle(perm)
        tests.append(fmt(perm))
    return tests
