DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a permutation of `1, ..., n`, sort it using two stacks. You repeatedly either move the next input element onto stack 1 or stack 2, or move the top element of either stack to the output. The output must be `1, 2, ..., n`. For each input element print the stack it should go to, or print `IMPOSSIBLE` if no assignment works. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains the permutation.

**Output**

- Print `n` integers (`1` or `2`): for each input element, the stack it goes to. Or print the single word `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- the input is a permutation of `1, ..., n`
'''

HINTS = ['Think about pairs (x, y) that cannot share a stack: if x comes before y, y is larger than x, and y is pushed before the last smaller-than-x element is popped, they must differ. This yields a graph whose bipartiteness decides feasibility.']

SAMPLES = [('5\n2 3 1 5 4\n', '1 2 1 1 2\n')]


def gen(rng):
    def make(perm):
        return f"{len(perm)}\n" + ' '.join(map(str, perm)) + "\n"

    def shuffled(n):
        p = list(range(1, n + 1))
        rng.shuffle(p)
        return p

    tests = [
        make([2, 3, 1, 5, 4]),
        make([1]),
        make([5, 2, 4, 1, 6, 3]),
        make(list(range(1, 101))),
        make(list(range(100, 0, -1))),
        make(shuffled(1000)),
        make(shuffled(5000)),
    ]
    # One maximum-size test.
    tests.append(make(shuffled(30000)))
    return tests
