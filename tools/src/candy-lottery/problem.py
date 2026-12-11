DIFFICULTY = 'Easy'
COMPARE = 'float:1e-6'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` children, and each child independently receives a uniformly random integer number of candies between `1` and `k`. What is the expected value of the maximum number of candies received by any child?

**Input**

- The only input line contains two integers `n` and `k`.

**Output**

Print the expected maximum rounded to six decimal places.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ k ≤ 100
'''

HINTS = ['Use E[max] = sum over m of P(max ≥ m). The maximum is at most m-1 exactly when every child gets at most m-1 candies.']

SAMPLES = [('2 3\n', '2.444444\n')]


def gen(rng):
    tests = [
        '1 1\n',
        '1 100\n',
        '100 1\n',
        '2 3\n',
        '100 100\n',
    ]
    for _ in range(5):
        tests.append(f'{rng.randint(1, 100)} {rng.randint(1, 100)}\n')
    return tests


def solve(inp):
    n, k = map(int, inp.split()[:2])
    # Tail-sum formula with a different grouping than the editorial:
    # E[max] = sum_{m=1..k} P(max >= m) = sum_{m=1..k} (1 - ((m-1)/k)^n).
    expected = 0.0
    for m in range(1, k + 1):
        expected += 1.0 - ((m - 1) / k) ** n
    return f'{expected:.6f}\n'
