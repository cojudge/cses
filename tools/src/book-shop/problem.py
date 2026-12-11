DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A bookshop sells `n` different books, each with a known price and number of pages. You have a budget of `x` and may buy each book at most once. What is the largest total number of pages you can buy without exceeding the budget?

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `h[1], ..., h[n]`: the book prices.
- The third line contains `n` integers `s[1], ..., s[n]`: the page counts.

**Output**

The maximum total number of pages.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ x ≤ 10^5
- 1 ≤ h[i], s[i] ≤ 1000
'''

HINTS = ['This is 0/1 knapsack. Keep best[b] = most pages for budget b and iterate budgets downwards so each book is used once.']

SAMPLES = [('4 10\n4 8 5 3\n5 12 8 1\n', '13\n')]


def gen(rng):
    def case(n, x, hh, ss):
        h = [rng.randint(1, hh) for _ in range(n)]
        s = [rng.randint(1, ss) for _ in range(n)]
        return f'{n} {x}\n' + ' '.join(map(str, h)) + '\n' + ' '.join(map(str, s)) + '\n'
    return [
        '1 1\n1\n1\n', '1 5\n6\n100\n', '3 10\n5 5 5\n3 4 5\n',
        case(5, 20, 10, 10), case(20, 100, 30, 100), case(100, 1000, 100, 1000),
        case(500, 20000, 1000, 1000), case(1000, 3000, 1000, 1000),
        case(1000, 100000, 1000, 1000),
    ]
