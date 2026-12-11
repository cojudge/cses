DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given `n` cubes, in a fixed order, with sizes `k[1], ..., k[n]`. Process them one by one: each cube is either placed on top of an existing tower, provided that the cube currently at the top of that tower is strictly larger, or it starts a new tower. A cube is never moved after it is placed.

Find the minimum possible number of towers.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `k[1], ..., k[n]`.

**Output**

One integer: the minimum number of towers.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k[i] ≤ 10^9
'''

HINTS = ['Put each cube on the tower whose top is the smallest value strictly larger than the cube; keep the tower tops in sorted order.']

SAMPLES = [('5\n3 8 2 1 5\n', '2\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    B = 10**9
    return [
        '1\n4\n', '5\n2 2 2 2 2\n', '5\n1 2 3 4 5\n', '5\n5 4 3 2 1\n',
        f'10\n{line(ints(rng, 10, 1, 5))}\n', f'50\n{line(ints(rng, 50, 1, 20))}\n',
        f'1000\n{line(ints(rng, 1000, 1, 10**4))}\n',
        f'10000\n{line(ints(rng, 10000, 1, 30000))}\n',
        f'200000\n{line(range(1, 200001))}\n',
        f'20000\n{line(ints(rng, 20000, 1, 10**6))}\n',
    ]
