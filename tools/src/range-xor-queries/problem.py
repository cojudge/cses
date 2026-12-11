DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
An array `x[1], x[2], ..., x[n]` is fixed throughout. Answer `q` questions, each asking for the xor of all elements whose positions lie in a given interval `[a, b]`, that is, the value `x[a] ^ x[a+1] ^ ... ^ x[b]`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines, each with two integers `a` and `b`.

**Output**

For each question, print the xor of the interval on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Xor is its own inverse: xoring a prefix twice cancels it, so the interval xor is pref[b] ^ pref[a-1] for prefix xors pref.']

SAMPLES = [('8 4\n3 2 4 5 1 1 5 3\n2 4\n5 6\n1 8\n3 3\n', '3\n0\n6\n4\n')]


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
        '4 3\n9 9 9 9\n1 4\n1 2\n3 3\n',
        '5 5\n1 2 4 8 16\n1 5\n1 1\n5 5\n2 4\n3 3\n',
        '5 4\n5 4 3 2 1\n1 5\n5 5\n1 3\n4 5\n',
        case(10, 10, 20),
        case(8000, 8000, 100),
        '200000 200000\n' + ' '.join(['100'] * 200000) + '\n' + ('1 200000\n' * 200000),
    ]


def solve(inp):
    data = list(map(int, inp.split()))
    n, q = data[0], data[1]
    pref = [0]
    cur = 0
    for v in data[2:2 + n]:
        cur ^= v
        pref.append(cur)
    out = []
    idx = 2 + n
    for _ in range(q):
        a, b = data[idx], data[idx + 1]
        idx += 2
        out.append(str(pref[b] ^ pref[a - 1]))
    return '\n'.join(out) + '\n'
