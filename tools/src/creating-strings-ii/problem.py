DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
Given a string `s` of lowercase letters, count how many different strings can be formed by rearranging its characters. Two rearrangements that differ only in which occurrence of a repeated letter is used are considered the same string. Print the count modulo `1\,000\,000\,007`.

**Input**

- The only input line contains the string `s`.

**Output**

The number of distinct rearrangements modulo `1\,000\,000\,007`.

**Constraints:**

- 1 ≤ |s| ≤ 10^6
- each character of `s` is between `a` and `z`
'''

HINTS = ['If letter c occurs cnt[c] times, the answer is |s|! divided by the product of cnt[c]! over all letters, computed with factorials and modular inverses.']

SAMPLES = [('aabac\n', '20\n')]


def gen(rng):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    tests = [
        'a\n',
        'aaaa\n',
        'abc\n',
        'zyxwvutsrqponmlkjihgfedcba\n',
        'a' * 1000 + '\n',
    ]
    tests.append(''.join(rng.choices(alphabet, k=100)) + '\n')
    tests.append(''.join(rng.choices('abcdef', k=50000)) + '\n')
    tests.append(''.join(rng.choices(alphabet, k=200000)) + '\n')
    return tests


def solve(inp):
    mod = 1000000007
    s = inp.split()[0].strip() if inp.split() else ''
    n = len(s)
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    fact = [1] * (n + 1)
    for i in range(2, n + 1):
        fact[i] = fact[i - 1] * i % mod
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], mod - 2, mod)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % mod
    ans = fact[n]
    for c in counts:
        if c:
            ans = ans * inv_fact[c] % mod
    return f'{ans}\n'
