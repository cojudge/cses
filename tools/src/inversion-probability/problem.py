DIFFICULTY = 'Medium'
COMPARE = 'float:1e-6'
TIME_LIMIT_MS = 2000

STATEMENT = '''
An array `x[1], ..., x[n]` is formed by choosing each `x[i]` independently and uniformly at random from the integers `1, ..., r[i]`. An inversion is a pair of indices `(a, b)` with `a < b` and `x[a] > x[b]`. What is the expected number of inversions in the array?

**Input**

- The first input line contains `n`.
- The second line contains `n` integers `r[1], ..., r[n]`.

**Output**

Print the expected number of inversions rounded to six decimal places.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ r[i] ≤ 100
'''

HINTS = ['By linearity of expectation, add the inversion probability of each pair (i, j). Count the value pairs (u, v) with u > v directly.']

SAMPLES = [('3\n5 2 7\n', '1.057143\n')]


def gen(rng):
    tests = [
        '1\n100\n',
        '2\n1 100\n',
        '2\n100 1\n',
        '3\n5 2 7\n',
    ]
    for _ in range(4):
        n = rng.randint(1, 100)
        vals = [rng.randint(1, 100) for _ in range(n)]
        tests.append(f'{n}\n' + ' '.join(map(str, vals)) + '\n')
    # One maximum-size test.
    vals = [rng.randint(1, 100) for _ in range(100)]
    tests.append('100\n' + ' '.join(map(str, vals)) + '\n')
    tests.append('100\n' + ' '.join(['100'] * 100) + '\n')
    return tests


def solve(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    r = data[1:1 + n]
    expected = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            # Count pairs (u in 1..r[i], v in 1..r[j]) with u > v by
            # summing over u: v can be 1..min(u-1, r[j]).
            favourable = sum(min(u - 1, r[j]) for u in range(1, r[i] + 1))
            expected += favourable / (r[i] * r[j])
    return f'{expected:.6f}\n'
