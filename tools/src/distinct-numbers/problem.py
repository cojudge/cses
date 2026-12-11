DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given a list of `n` integers. Count how many distinct values the list contains.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

The number of distinct values.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Sort the values and count positions where a value differs from the one before it, or put them all in a hash set.']

SAMPLES = [('5\n2 3 2 2 3\n', '2\n')]


def gen(rng):
    tests = ['1\n7\n', '3\n1000000000 1000000000 1000000000\n', '4\n1 2 3 4\n']
    tests.append(f'5000\n' + ' '.join(str(rng.randint(1, 10**9)) for _ in range(5000)) + '\n')
    n = 100000
    tests.append(f'{n}\n' + ' '.join(str(rng.randint(1, 10**9)) for _ in range(n)) + '\n')
    tests.append(f'{n}\n' + ' '.join(str(i % 5000 + 1) for i in range(n)) + '\n')
    return tests


def solve(inp):
    a = inp.split()
    return f'{len(set(a[1:1 + int(a[0])]))}\n'
