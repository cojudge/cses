DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
An array `x[1], x[2], ..., x[n]` never changes. Answer `q` questions, each asking for the smallest element whose position lies in a given interval `[a, b]`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines, each with two integers `a` and `b`.

**Output**

For each question, print the minimum `x[a], ..., x[b]` on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['A sparse table stores the minimum of every block of length 2^k, so any interval is covered by two overlapping blocks.', 'An iterative segment tree also answers each query in logarithmic time.']

SAMPLES = [('8 4\n3 2 4 5 1 1 5 3\n2 4\n5 6\n1 8\n3 3\n', '2\n1\n1\n4\n')]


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
        '5 4\n7 7 7 7 7\n1 5\n2 3\n5 5\n1 1\n',
        '5 5\n1 2 3 4 5\n1 5\n1 1\n5 5\n2 4\n3 3\n',
        '5 4\n5 4 3 2 1\n1 5\n5 5\n1 3\n4 5\n',
        '6 3\n1000000000 1 1000000000 1 1000000000 999999999\n1 6\n3 5\n6 6\n',
        case(10, 10, 20),
        case(8000, 8000, 100),
        '200000 200000\n' + ' '.join(['100'] * 200000) + '\n' + ('1 200000\n' * 200000),
    ]
