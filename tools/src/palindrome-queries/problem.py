DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a string of length `n` over the lowercase letters `a`–`z`, with positions numbered `1, 2, ..., n`. Process `m` operations:

- `1 k x`: change the character at position `k` to `x`.
- `2 a b`: determine whether the substring from position `a` to position `b` (both included) is a palindrome, that is, it reads the same forwards and backwards.

**Input**

- The first line contains `n` and `m`.
- The second line contains the string.
- Then there are `m` lines describing the operations, each either `1 k x` or `2 a b`.

**Output**

For each operation of the second kind, print `YES` if the substring is a palindrome, otherwise print `NO`.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Give every position a polynomial hash weight: a substring is a palindrome exactly when its forward hash equals its reversed hash.',
         'Fenwick trees over the forward and inverse weights support point changes and range hash queries in logarithmic time; two mod primes make collisions negligible.']

SAMPLES = [('7 5\naybabtu\n2 3 5\n1 3 x\n2 3 5\n1 5 x\n2 3 5\n', 'YES\nNO\nYES\n')]


def gen(rng):
    def fmt(s, queries):
        return f'{len(s)} {len(queries)}\n{s}\n' + ''.join(' '.join(map(str, qu)) + '\n' for qu in queries)

    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    def random_queries(n, m, alphabet):
        queries = []
        for _ in range(m):
            if rng.random() < 0.5:
                queries.append((1, rng.randint(1, n), rng.choice(alphabet)))
            else:
                a, b = sorted((rng.randint(1, n), rng.randint(1, n)))
                queries.append((2, a, b))
        return queries

    max_queries = [(1, 100000, 'b')] + [(2, 1, 200000)] * 99999

    return [
        fmt('a', [(2, 1, 1), (1, 1, 'z'), (2, 1, 1)]),
        fmt('abca', [(2, 1, 4), (2, 1, 1), (2, 2, 3), (1, 2, 'c'), (2, 1, 4)]),
        fmt('aaaaa', [(2, 1, 5), (2, 2, 4), (1, 3, 'b'), (2, 1, 5), (2, 1, 2), (2, 3, 3)]),
        fmt('abababab', [(2, 1, 7), (2, 1, 8), (2, 2, 8), (1, 8, 'a'), (2, 1, 8), (2, 1, 7)]),
        fmt(random_text(1000, 'abc'), random_queries(1000, 1000, 'abc')),
        fmt(random_text(10000, 'ab'), random_queries(10000, 10000, 'ab')),
        fmt('a' * 200000, max_queries),
    ]
