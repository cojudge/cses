DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You have `n` coins with given positive integer values. Find every sum of money that can be formed by choosing some subset of the coins (each coin used at most once). The empty subset, which gives 0, is not counted.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`: the coin values.

**Output**

On the first line print `k`, the number of distinct possible sums. On the second line print the `k` sums in increasing order.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x[i] ≤ 1000
'''

HINTS = ['Maintain a boolean table reachable[s]. For each coin, every currently reachable sum s makes s + coin reachable (process sums downwards or use a copy).']

SAMPLES = [('4\n4 2 5 2\n', '9\n2 4 5 6 7 8 9 11 13\n')]


def gen(rng):
    def case(n, hi):
        return f'{n}\n' + ' '.join(str(rng.randint(1, hi)) for _ in range(n)) + '\n'
    return [
        '1\n1\n', '1\n1000\n', '2\n1 1\n', '3\n3 3 3\n', '3\n1 2 4\n', '5\n1000 1000 1000 1000 1000\n',
        case(10, 10), case(30, 50), case(100, 5), case(100, 100),
        '100\n' + ' '.join(['1000'] * 100) + '\n',
        '100\n' + ' '.join(str(2 * i + 2) for i in range(100)) + '\n',
    ]
