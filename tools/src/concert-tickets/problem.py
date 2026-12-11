DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` concert tickets, each with a price. `m` customers arrive one after another. Each customer names the maximum price they are willing to pay and then buys the most expensive remaining ticket whose price does not exceed that maximum. A sold ticket is gone.

For every customer, print the price they pay.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `h[1], ..., h[n]`: the ticket prices.
- The third line contains `m` integers `t[1], ..., t[m]`: the maximum prices, in the order the customers arrive.

**Output**

`m` lines: the price each customer pays, or `-1` if they cannot buy any ticket.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ h[i], t[i] ≤ 10^9
'''

HINTS = ['Keep the remaining prices in a sorted multiset. For each customer find the largest price ≤ t and remove it.']

SAMPLES = [('5 3\n5 3 7 8 5\n4 8 3\n', '3\n8\n-1\n')]


def gen(rng):
    def case(n, m, hi, thi):
        h = [rng.randint(1, hi) for _ in range(n)]
        t = [rng.randint(1, thi) for _ in range(m)]
        return f'{n} {m}\n' + ' '.join(map(str, h)) + '\n' + ' '.join(map(str, t)) + '\n'
    return [
        '1 1\n5\n4\n', '1 2\n5\n5 5\n', '3 3\n1 1 1\n1 1 1\n',
        case(10, 10, 20, 20), case(1000, 1000, 100, 100),
        case(100000, 100000, 10**6, 10**6),
    ]
