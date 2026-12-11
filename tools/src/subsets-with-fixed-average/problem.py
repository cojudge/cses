DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a target average `a`. Count the number of non-empty subsets whose average (sum divided by size) is exactly `a`, modulo `1000000007`.

**Input**

- The first line contains `n` and `a`.
- The second line contains `n` integers `x1, ..., xn`.

**Output**

Print the count modulo `1000000007`.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ a ≤ 500
- 1 ≤ xi ≤ 500
'''

HINTS = ['A subset has average a exactly when the sum of (xi - a) over it is zero.',
         'DP over subset size and shifted sum of (xi - a) values counts such subsets in O(n^2 · sum).']

SAMPLES = [('5 2\n1 1 2 3 4\n', '7\n')]


def gen(rng):
    def fmt(a, values):
        return f'{len(values)} {a}\n' + ' '.join(map(str, values)) + '\n'

    def random_values(n, hi):
        return [rng.randint(1, hi) for _ in range(n)]

    return [
        fmt(2, [1]),
        fmt(500, [500] * 500),
        fmt(1, [1] * 500),
        fmt(250, random_values(500, 500)),
        fmt(7, random_values(100, 10)),
    ]
