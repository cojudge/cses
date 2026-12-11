DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
An array `x[1], x[2], ..., x[n]` is fixed throughout. Answer `q` questions, each asking for the sum of the elements whose positions lie in a given interval `[a, b]`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines, each with two integers `a` and `b`.

**Output**

For each question, print the sum `x[a] + ... + x[b]` on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Build prefix sums where pref[i] is the sum of the first i elements; the answer for [a, b] is pref[b] - pref[a-1].']

SAMPLES = [('8 4\n3 2 4 5 1 1 5 3\n2 4\n5 6\n1 8\n3 3\n', '11\n2\n24\n4\n')]


def gen(rng):
    def case(n, q, hi):
        x = [rng.randint(1, hi) for _ in range(n)]
        queries = []
        for _ in range(q):
            a, b = sorted((rng.randint(1, n), rng.randint(1, n)))
            queries.append(f'{a} {b}\n')
        return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + ''.join(queries)
    return [
        '1 1\n1000000000\n1 1\n',
        '5 3\n1000000000 1000000000 1000000000 1000000000 1000000000\n1 5\n3 3\n2 4\n',
        '5 5\n1 2 3 4 5\n1 5\n1 1\n5 5\n2 4\n3 3\n',
        '5 4\n5 4 3 2 1\n1 5\n5 5\n1 3\n4 5\n',
        case(10, 10, 20),
        case(1000, 1000, 100),
        case(200000, 200000, 10),
        '200000 200000\n' + ' '.join(['10'] * 200000) + '\n' + ('1 200000\n' * 200000),
    ]


def solve(inp):
    data = list(map(int, inp.split()))
    n, q = data[0], data[1]
    pref = [0]
    total = 0
    for v in data[2:2 + n]:
        total += v
        pref.append(total)
    out = []
    idx = 2 + n
    for _ in range(q):
        a, b = data[idx], data[idx + 1]
        idx += 2
        out.append(str(pref[b] - pref[a - 1]))
    return '\n'.join(out) + '\n'
