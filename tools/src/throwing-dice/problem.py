DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Count the number of ways to obtain the total sum `n` by throwing a standard six-sided die one or more times. Each throw gives a result between `1` and `6`, and the order of throws distinguishes two outcomes. Print the count modulo `1\,000\,000\,007`.

**Input**

- The only input line contains `n`.

**Output**

Print the number of ways modulo `1\,000\,000\,007`.

**Constraints:**

- 1 ≤ n ≤ 10^18
'''

HINTS = ['Let f[s] be the number of ways to reach sum s; then f[s] = f[s-1]+...+f[s-6]. Exponentiate the 6x6 companion matrix to reach n in O(log n).']

SAMPLES = [('8\n', '125\n')]


def gen(rng):
    tests = ['1\n', '2\n', '6\n', '7\n', '10\n', '100\n']
    tests.append(f'{rng.randint(1, 10**18)}\n')
    tests.append('1000000000000000000\n')
    tests.append(f'{rng.randint(1, 1000000)}\n')
    return tests


def solve(inp):
    mod = 1000000007
    n = int(inp.split()[0])

    def mat_mul(left, right):
        size = 6
        out = [[0] * size for _ in range(size)]
        for i in range(size):
            for k in range(size):
                if left[i][k]:
                    lik = left[i][k]
                    row = right[k]
                    orow = out[i]
                    for j in range(size):
                        orow[j] = (orow[j] + lik * row[j]) % mod
        return out

    def mat_pow(mat, exp):
        size = 6
        result = [[1 if i == j else 0 for j in range(size)] for i in range(size)]
        while exp > 0:
            if exp & 1:
                result = mat_mul(result, mat)
            mat = mat_mul(mat, mat)
            exp >>= 1
        return result

    transition = [[1] * 6] + [[1 if i == j else 0 for j in range(6)] for i in range(5)]
    powered = mat_pow(transition, n)
    # State at 0 is [f[0], f[-1], ...] = [1, 0, ..., 0], so f[n] is entry (0,0).
    return f'{powered[0][0]}\n'
