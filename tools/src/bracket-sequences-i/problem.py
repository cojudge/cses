DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Count how many sequences of length `n` consisting of opening brackets `(` and closing brackets `)` are correctly balanced: every prefix contains at least as many opening brackets as closing brackets, and the whole sequence contains equally many of both. Print the count modulo `1\,000\,000\,007`.

**Input**

- The only input line contains `n`.

**Output**

Print the number of valid bracket sequences of length `n` modulo `1\,000\,000\,007`. If none exist, print `0`.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['Odd lengths are impossible. For even length 2k the answer is the Catalan number C(2k, k) / (k+1).']

SAMPLES = [('6\n', '5\n')]


def gen(rng):
    tests = ['1\n', '2\n', '3\n', '4\n', '10\n', '100000\n', '999999\n']
    for _ in range(2):
        tests.append(f'{rng.randint(1, 1000)}\n')
    tests.append('1000000\n')
    return tests


def solve(inp):
    mod = 1000000007
    n = int(inp.split()[0])
    if n % 2:
        return '0\n'
    k = n // 2

    def fact_mod(v):
        result = 1
        for i in range(2, v + 1):
            result = result * i % mod
        return result

    ans = fact_mod(n)
    ans = ans * pow(fact_mod(k), mod - 2, mod) % mod
    ans = ans * pow(fact_mod(k), mod - 2, mod) % mod
    ans = ans * pow(k + 1, mod - 2, mod) % mod
    return f'{ans}\n'
