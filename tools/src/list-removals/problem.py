DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A list initially contains `n` integers `x[1], ..., x[n]`. Then `n` removals happen one after another. Removal `i` deletes the element currently at position `p[i]` in the list, where positions are counted from the left starting at `1` in the *current* list (so after each removal the remaining elements shift together).

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- The third line contains `n` integers `p[1], ..., p[n]`.

**Output**

The removed elements in the order they are removed, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ p[i] ≤ n - i + 1
'''

HINTS = ['Keep a Fenwick tree with 1 for every element still present; find the position of the p[i]-th one and then mark it removed.', 'A linked list does not help because positions are given by rank, not by identity.']

SAMPLES = [('5\n2 6 1 4 2\n3 1 3 1 1\n', '1 2 2 6 4\n')]


def gen(rng):
    def with_positions(positions):
        n = len(positions)
        x = [rng.randint(1, 10**9) for _ in range(n)]
        return f'{n}\n' + ' '.join(map(str, x)) + '\n' + ' '.join(map(str, positions)) + '\n'
    def random_positions(n):
        return [rng.randint(1, n - i) for i in range(n)]
    return [
        '1\n42\n1\n',
        with_positions([1] * 20),
        with_positions(list(range(20, 0, -1))),
        with_positions([1, 1, 2, 1, 3, 2, 1, 3, 1, 1]),
        with_positions(random_positions(100)),
        with_positions(random_positions(8000)),
        with_positions([1] * 200000),
    ]
