DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A company has `n` employees and `n` tasks. The cost of assigning task `j` to employee `i` is given. Every employee must be assigned to exactly one task, and every task gets exactly one employee. Find a minimum-total-cost assignment and print it.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `n` integers: the costs for that employee to do each task.

**Output**

First print the minimum total cost. Then print `n` lines, each with two integers `a b` meaning employee `a` is assigned task `b`. If there are several optimal assignments, print any of them.

**Constraints:**

- 1 ≤ n ≤ 200
- 1 ≤ cij ≤ 1000
'''

HINTS = ['This is a minimum-weight perfect matching in a bipartite graph, solved by the Hungarian algorithm in O(n^3).',
         'Maintain row and column potentials (dual variables) and repeatedly grow an alternating tree to find the cheapest augmenting assignment for the next employee.']

SAMPLES = [('4\n17 8 16 9\n7 15 12 19\n6 9 10 11\n14 7 13 10\n', '33\n1 4\n2 1\n3 3\n4 2\n')]


def gen(rng):
    def fmt(matrix):
        n = len(matrix)
        return f'{n}\n' + ''.join(' '.join(map(str, row)) + '\n' for row in matrix)

    def random_matrix(n, hi):
        return [[rng.randint(1, hi) for _ in range(n)] for _ in range(n)]

    identity = [[1 if i == j else 1000 for j in range(6)] for i in range(6)]
    anti = [[1 if j == 5 - i else 1000 for j in range(6)] for i in range(6)]
    all_equal = [[1000] * 10 for _ in range(10)]

    return [
        fmt([[42]]),
        fmt(identity),
        fmt(anti),
        fmt(all_equal),
        fmt(random_matrix(50, 1000)),
        fmt(random_matrix(200, 1000)),
    ]
