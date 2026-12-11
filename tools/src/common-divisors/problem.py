DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` positive integers. Choose two different positions in the array so that the greatest common divisor of the two chosen values is as large as possible, and print that largest possible value.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

The maximum greatest common divisor over all pairs of positions.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^6
'''

HINTS = ['Count how many array values are multiples of each d, scanning d from large to small; the first d occurring at least twice is the answer.']

SAMPLES = [('5\n3 14 15 7 9\n', '7\n')]


def gen(rng):
    tests = [
        '2\n6 10\n',
        '2\n1000000 999999\n',
        '3\n1000000 1000000 500000\n',
        '4\n999983 999983 12345 999983\n',
        '5\n42 42 42 42 42\n',
        '6\n2 3 5 7 11 13\n',
    ]
    tests.append('100\n' + ' '.join(str(rng.randint(1, 1000)) for _ in range(100)) + '\n')
    n = 30000
    tests.append(f'{n}\n' + ' '.join(str(rng.randint(1, 10**6)) for _ in range(n)) + '\n')
    return tests
