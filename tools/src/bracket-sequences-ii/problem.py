DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A bracket sequence is built from opening brackets `(` and closing brackets `)`. It is valid when every prefix contains at least as many opening brackets as closing brackets, and the whole sequence contains equally many of both. You are given the length `n` of a valid sequence and a fixed prefix of it. Count how many valid bracket sequences of length `n` begin with exactly that prefix, modulo `1\\,000\\,000\\,007`.

**Input**

- The first line contains `n`.
- The second line contains the given prefix, a string of `k` brackets.

**Output**

Print the number of completions modulo `1\\,000\\,000\\,007`. If the prefix can never be extended to a valid sequence, print `0`.

**Constraints:**

- 1 ≤ k ≤ n ≤ 10^6
'''

HINTS = ['Track the balance (opens minus closes) through the prefix; it must never go negative. The rest is a walk back to balance 0 that stays nonnegative, counted by reflection.']

SAMPLES = [('6\n(()\n', '2\n')]


def gen(rng):
    tests = [
        '1\n(\n',
        '2\n()\n',
        '2\n)(\n',
        '4\n))))\n',
        '5\n((\n',
        '6\n(((\n',
        '6\n(()\n',
        '100\n' + '(' * 50 + ')' * 25 + '\n',
    ]
    # Random valid sequences, truncated to a random prefix length.
    for _ in range(3):
        half = rng.randint(1, 500)
        seq = []
        bal = 0
        oi = ci = 0
        for _ in range(2 * half):
            if ci == half or (oi < half and bal == 0) or (oi < half and rng.random() < 0.5):
                seq.append('(')
                bal += 1
                oi += 1
            else:
                seq.append(')')
                bal -= 1
                ci += 1
        full = ''.join(seq)
        pref_len = rng.randint(1, 2 * half)
        tests.append(f'{2 * half}\n{full[:pref_len]}\n')
    # Random arbitrary prefixes (often invalid).
    for _ in range(2):
        n = rng.randint(1, 1000)
        k = rng.randint(1, n)
        pref = ''.join(rng.choice('()') for _ in range(k))
        tests.append(f'{n}\n{pref}\n')
    # One maximum-size test: n = 10^6, a long valid prefix with a large
    # balance, so the completion count needs factorials up to 10^6.
    pref = '(' * 100000 + ')' * 50000 + '(' * 10000
    tests.append(f'1000000\n{pref}\n')
    return tests


def solve(inp):
    mod = 1000000007
    lines = inp.split()
    n = int(lines[0])
    pref = lines[1] if len(lines) > 1 else ''
    bal = 0
    for ch in pref:
        bal += 1 if ch == '(' else -1
        if bal < 0:
            return '0\n'
    r = n - len(pref)
    if r < bal or (r - bal) % 2:
        return '0\n'
    ups = (r - bal) // 2
    fact = [1] * (r + 1)
    for i in range(2, r + 1):
        fact[i] = fact[i - 1] * i % mod
    inv_fact = [1] * (r + 1)
    if r:
        inv_fact[r] = pow(fact[r], mod - 2, mod)
        for i in range(r, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % mod

    def choose(nn, kk):
        if kk < 0 or kk > nn:
            return 0
        return fact[nn] * inv_fact[kk] % mod * inv_fact[nn - kk] % mod

    # Reflection principle: total walks minus those that dip below zero.
    ans = (choose(r, ups) - choose(r, ups - 1)) % mod
    return f'{ans}\n'
