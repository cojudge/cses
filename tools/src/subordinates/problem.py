DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A company has `n` employees, numbered `1, 2, ..., n`, and employee `1` is the general director. Every other employee has exactly one direct boss, and following boss links always leads up to the general director, so the hierarchy forms a rooted tree.

For each employee, count all employees below them in the hierarchy — both direct subordinates and subordinates of subordinates. An employee with nobody below them has a count of `0`.

**Input**

- The first line contains `n`.
- The second line contains `n - 1` integers: for each employee `2, 3, ..., n`, their direct boss.

**Output**

`n` integers, separated by spaces: for each employee `1, 2, ..., n` in order, the number of their subordinates.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
'''

HINTS = ['Build the rooted tree of direct reports, then process employees from the leaves upward: a subtree size is 1 plus the subtree sizes of its children.']

SAMPLES = [('5\n1 1 2 3\n', '4 1 1 0 0\n')]


def gen(rng):
    def from_parents(parents):
        return f'{len(parents) + 1}\n' + ' '.join(map(str, parents)) + '\n'

    def chain(n):
        return list(range(1, n))

    def star(n):
        return [1] * (n - 1)

    def balanced(n):
        return [i // 2 for i in range(2, n + 1)]

    def random_parents(n):
        return [rng.randint(1, i - 1) for i in range(2, n + 1)]

    return [
        from_parents([]),
        from_parents([1]),
        from_parents(star(6)),
        from_parents(chain(6)),
        from_parents(balanced(15)),
        from_parents(random_parents(1000)),
        from_parents(random_parents(10000)),
        from_parents(chain(200000)),
    ]
