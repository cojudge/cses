DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Given a list of `n` positive integers, count the pairs of positions `i < j` whose values are coprime, meaning their greatest common divisor equals `1`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the number of coprime pairs.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ x[i] ≤ 10^6
'''

HINTS = ['Let cnt[d] be how many array values are divisible by d. The answer is the sum over d of mu(d) * C(cnt[d], 2), where mu is the Möbius function.']

SAMPLES = [('8\n5 4 20 1 16 17 5 15\n', '19\n')]


def gen(rng):
    tests = [
        '1\n1\n',
        '1\n1000000\n',
        '5\n1 1 1 1 1\n',
        '4\n2 4 6 8\n',
        '6\n6 10 15 30 7 11\n',
        '1000\n' + ' '.join(['720720'] * 1000) + '\n',
    ]
    tests.append('1000\n' + ' '.join(str(rng.randint(1, 100)) for _ in range(1000)) + '\n')
    # One large test.
    tests.append('30000\n' + ' '.join(str(rng.randint(1, 10**6)) for _ in range(30000)) + '\n')
    return tests
