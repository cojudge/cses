DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a string, for every position calculate the length of the longest palindrome that ends exactly at that position. A palindrome reads the same forwards and backwards; a single character is a palindrome of length `1`.

**Input**

- The only input line contains a string of length `n` consisting of lowercase letters `a`–`z`.

**Output**

Print `n` integers separated by spaces: the length of the longest palindrome ending at each position, in order.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
'''

HINTS = ['Manacher\'s algorithm gives, for every centre, the radius of the longest palindrome around it in linear time. Sweep the right end once, keeping the earliest centre whose palindrome still reaches it.']

SAMPLES = [('ababbababaa\n', '1 1 3 3 2 4 6 8 5 5 2\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    tests = [
        'a\n',
        'aa\n',
        'ab\n',
        'aaa\n',
        'ababa\n',
        'ababbababaa\n',
        random_text(1000, 'ab'),
        'a' * 100000,
        random_text(20000, 'ab'),
    ]
    # One large test.
    tests.append(random_text(50000, 'ab'))
    return tests


def solve(inp):
    s = inp.split()[0]
    n = len(s)

    # Manacher radii: d1[c] = number of odd palindromes centred at c,
    # d2[c] = number of even palindromes centred between c-1 and c.
    d1 = [0] * n
    left, right = 0, -1
    for c in range(n):
        k = 1 if c > right else min(d1[left + right - c], right - c + 1)
        while c - k >= 0 and c + k < n and s[c - k] == s[c + k]:
            k += 1
        d1[c] = k
        k -= 1
        if c + k > right:
            left, right = c - k, c + k

    d2 = [0] * n
    left, right = 0, -1
    for c in range(n):
        k = 0 if c > right else min(d2[left + right - c + 1], right - c + 1)
        while c - k - 1 >= 0 and c + k < n and s[c - k - 1] == s[c + k]:
            k += 1
        d2[c] = k
        k -= 1
        if c + k > right:
            left, right = c - k - 1, c + k

    # Sweep the right end r. Among odd centres whose palindrome reaches
    # r (c <= r <= c + d1[c] - 1) the earliest centre gives the longest
    # odd palindrome ending at r; the pointer only moves forward.
    # The same holds for even centres with c + d2[c] - 1 >= r.
    ans = []
    odd_lo = 0
    even_lo = 0
    for r in range(n):
        while odd_lo <= r and odd_lo + d1[odd_lo] - 1 < r:
            odd_lo += 1
        best = 2 * (r - odd_lo) + 1
        while even_lo <= r and even_lo + d2[even_lo] - 1 < r:
            even_lo += 1
        if even_lo <= r:
            best = max(best, 2 * (r - even_lo + 1))
        ans.append(str(best))
    return ' '.join(ans) + '\n'
