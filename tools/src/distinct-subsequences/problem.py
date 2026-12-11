DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You can delete any number of characters from the given string, keeping the order of the remaining characters; the result is a subsequence. Count how many *different* strings can be obtained this way (the empty string does not count, and subsequences using different positions but giving the same string count only once). Print the count modulo `1\\,000\\,000\\,007`.

**Input**

- The first input line contains a string of length `n` consisting of lowercase letters `a`–`z`.

**Output**

Print the number of distinct subsequences modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ n ≤ 5·10^5
'''

HINTS = ['Let dp be the number of distinct subsequences (including the empty one) of the processed prefix. Appending a character doubles dp, minus the duplicates created at its previous occurrence.']

SAMPLES = [('aybabtu\n', '103\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    tests = [
        'a\n',
        'aa\n',
        'ab\n',
        'aaa\n',
        'abc\n',
        'aybabtu\n',
        'zyxwvutsrqponmlkjihgfedcba\n',
        random_text(1000, 'abc'),
        'a' * 200000,
        random_text(50000, 'abcdefghijklmnopqrstuvwxyz'),
    ]
    # One large test.
    tests.append(random_text(100000, 'abcdefghijklmnopqrstuvwxyz'))
    return tests


def solve(inp):
    MOD = 1000000007
    s = inp.split()[0]
    # dp = distinct subsequences of the processed prefix, empty included.
    # last[c] = dp value just before the previous occurrence of c, which
    # is exactly the amount duplicated by appending c again.
    dp = 1
    last = [0] * 26
    for ch in s:
        c = ord(ch) - 97
        new_dp = (2 * dp - last[c]) % MOD
        last[c] = dp
        dp = new_dp
    return f'{(dp - 1) % MOD}\n'
