DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, count the subsets (including the empty subset) whose elements' product is a perfect square, modulo `1\\,000\\,000\\,007`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the count modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ n ≤ 5000
- 1 ≤ x[i] ≤ 5000
'''

HINTS = ['Replace each number by its square-free kernel (primes with odd exponent). A subset product is a square exactly when the xor of the kernels\' parity vectors is zero; the number of such subsets is 2^(n - rank) over GF(2).']

SAMPLES = [('4\n2 2 3 6\n', '4\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make([1]),
        make([2, 2, 3, 6]),
        make([4, 9, 16, 25]),
        make([2, 3, 5, 7, 11]),
        make([1, 1, 1]),
        make([6, 10, 15, 30]),
    ]
    tests.append(make([rng.randint(1, 5000) for _ in range(100)]))
    # One maximum-size test.
    tests.append(make([rng.randint(1, 5000) for _ in range(5000)]))
    return tests


def solve(inp):
    MOD = 1000000007
    data = list(map(int, inp.split()))
    n = data[0]
    xs = data[1:1 + n]

    limit = 5000
    spf = list(range(limit + 1))
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    prime_index = {}
    for v in range(2, limit + 1):
        if spf[v] == v:
            prime_index[v] = len(prime_index)

    def parity_mask(x):
        mask = 0
        while x > 1:
            p = spf[x]
            odd = 0
            while x % p == 0:
                x //= p
                odd ^= 1
            if odd:
                mask |= 1 << prime_index[p]
        return mask

    basis = {}
    rank = 0
    for x in xs:
        v = parity_mask(x)
        while v:
            b = v.bit_length() - 1
            if b in basis:
                v ^= basis[b]
            else:
                basis[b] = v
                rank += 1
                break
    return f'{pow(2, n - rank, MOD)}\n'
