"""Problems 9-16: Bit Strings .. Apple Division."""
from itertools import permutations

MOD = 10**9 + 7


def ints(s):
    return list(map(int, s.split()))


# 9. Bit Strings -------------------------------------------------------------

BITSTRINGS = dict(
    slug='bit-strings', cses=1617, title='Bit Strings',
    statement='''
Count the bit strings of length `n`, that is, strings made only of the characters `0` and `1`.

**Input**

A single integer `n`.

**Output**

The number of bit strings of length `n`, modulo 10^9 + 7.

**Constraints:**

- 1 ≤ n ≤ 10^6
''',
    hints=['The answer is 2^n. Multiply by 2 n times, taking the remainder each time, or use fast exponentiation.'],
    samples=[('3\n', '8\n')],
    gen=lambda rng: [f'{n}\n' for n in [1, 2, 30, 31, 32, 64, 1000, 999999, 1000000]],
    solve=lambda inp: f'{pow(2, int(inp), MOD)}\n',
)


# 10. Trailing Zeros ---------------------------------------------------------

def tz_solve(inp):
    n = int(inp)
    c, p = 0, 5
    while p <= n:
        c += n // p
        p *= 5
    return f'{c}\n'


TRAILING = dict(
    slug='trailing-zeros', cses=1618, title='Trailing Zeros',
    statement='''
Find how many zeros the decimal representation of `n!` = `1 · 2 · ... · n` ends with.

**Input**

A single integer `n`.

**Output**

The number of trailing zeros of `n!`.

**Constraints:**

- 1 ≤ n ≤ 10^9
''',
    hints=['Every trailing zero comes from a factor 10 = 2·5, and factors of 2 are more plentiful. Count factors of 5: n/5 + n/25 + n/125 + ...'],
    samples=[('20\n', '4\n')],
    gen=lambda rng: [f'{n}\n' for n in [1, 4, 5, 24, 25, 125, 390625, 244140625, 999999999, 1000000000, rng.randint(1, 10**9)]],
    solve=tz_solve,
)


# 11. Coin Piles -------------------------------------------------------------

def coin_ok(a, b):
    return (a + b) % 3 == 0 and 2 * a >= b and 2 * b >= a


def coin_solve(inp):
    v = ints(inp)
    t = v[0]
    return ''.join('YES\n' if coin_ok(v[1 + 2 * i], v[2 + 2 * i]) else 'NO\n' for i in range(t))


def coin_gen(rng):
    small = [(a, b) for a in range(0, 8) for b in range(0, 8)]
    tests = [f'{len(small)}\n' + ''.join(f'{a} {b}\n' for a, b in small)]
    t = 10000
    qs = []
    for _ in range(t):
        r = rng.random()
        if r < 0.4:  # valid: a = 2x + y, b = x + 2y
            x, y = rng.randint(0, 333333333), rng.randint(0, 333333333)
            qs.append((2 * x + y, x + 2 * y))
        elif r < 0.7:  # sum divisible by 3 but unbalanced
            a = rng.randint(0, 10**9)
            b = rng.randint(0, 10**9)
            b -= (a + b) % 3
            qs.append((a, max(b, 0)))
        else:
            qs.append((rng.randint(0, 10**9), rng.randint(0, 10**9)))
    qs[:4] = [(0, 0), (10**9, 5 * 10**8), (5 * 10**8, 10**9), (10**9, 10**9 - 1)]
    tests.append(f'{t}\n' + ''.join(f'{a} {b}\n' for a, b in qs))
    return tests


COINS = dict(
    slug='coin-piles', cses=1754, title='Coin Piles',
    statement='''
There are two piles of coins with `a` and `b` coins. In one move you either remove one coin from the left pile and two from the right pile, or two from the left pile and one from the right pile.

For each of `t` tests, decide whether both piles can be emptied completely.

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains two integers `a` and `b`.

**Output**

For each test, print `YES` if both piles can be emptied and `NO` otherwise.

**Constraints:**

- 1 ≤ t ≤ 10^5
- 0 ≤ a, b ≤ 10^9
''',
    hints=['Every move removes 3 coins, so a + b must be divisible by 3. Also neither pile may be more than twice the other.'],
    samples=[('3\n2 1\n2 2\n3 3\n', 'YES\nNO\nYES\n')],
    gen=coin_gen, solve=coin_solve,
)


# 12. Palindrome Reorder (checker) -------------------------------------------

def pal_solve(inp):
    s = inp.split()[0]
    cnt = [0] * 26
    for ch in s:
        cnt[ord(ch) - 65] += 1
    odd = [i for i in range(26) if cnt[i] % 2]
    if len(odd) > 1:
        return 'NO SOLUTION\n'
    half = ''.join(chr(65 + i) * (cnt[i] // 2) for i in range(26))
    mid = chr(65 + odd[0]) if odd else ''
    return half + mid + half[::-1] + '\n'


def pal_gen(rng):
    tests = ['A\n', 'AB\n', 'AAB\n', 'ABC\n', 'ZZZZ\n']
    half = ''.join(rng.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(49999))
    for extra in ('Q', 'QR', ''):
        # n = 99999 (solvable, odd middle), 100000 (two odd letters: impossible),
        # 99998 (solvable, no middle)
        s = list(half + half + extra)
        rng.shuffle(s)
        tests.append(''.join(s) + '\n')
    tests.append('A' * 10**6 + '\n')
    # 99999 letters A/B (one of them odd) plus a C: two odd counts, impossible
    tests.append(''.join(rng.choice('AB') for _ in range(99999)) + 'C\n')
    return tests


PALINDROME = dict(
    slug='palindrome-reorder', cses=1755, title='Palindrome Reorder', checker=True,
    statement='''
Rearrange the letters of a string so that it becomes a palindrome (it reads the same forwards and backwards).

**Input**

A single line with a string of `n` characters, each between `A` and `Z`.

**Output**

A palindrome that uses exactly the same letters. If there are several, print any of them. If it is impossible, print `NO SOLUTION`.

**Constraints:**

- 1 ≤ n ≤ 10^6
''',
    hints=['Count the letters. At most one letter may occur an odd number of times; it goes in the middle, and every other letter is split evenly between the two halves.'],
    samples=[('AAAACACBA\n', 'AACABACAA\n')],
    gen=pal_gen, solve=pal_solve,
)


# 13. Gray Code (checker) ----------------------------------------------------

def gray_solve(inp):
    n = int(inp)
    return ''.join(format(i ^ (i >> 1), f'0{n}b') + '\n' for i in range(1 << n))


GRAY = dict(
    slug='gray-code', cses=2205, title='Gray Code', checker=True,
    statement='''
A Gray code is a list of all `2^n` bit strings of length `n` in which any two consecutive strings differ in exactly one bit.

Construct a Gray code for the given `n`.

**Input**

A single integer `n`.

**Output**

`2^n` lines, each containing one bit string of length `n`. Every bit string of length `n` must appear exactly once, and consecutive lines must differ in exactly one bit. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 16
''',
    hints=['Build it recursively: take the code for n − 1 with a 0 in front, followed by the same code reversed with a 1 in front. Equivalently, the i-th string is i XOR (i >> 1).'],
    samples=[('2\n', '00\n01\n11\n10\n')],
    gen=lambda rng: [f'{n}\n' for n in [1, 3, 4, 7, 10, 15, 16]],
    solve=gray_solve,
)


# 14. Tower of Hanoi ---------------------------------------------------------

def hanoi_solve(inp):
    n = int(inp)
    moves = []

    def rec(k, a, b, c):  # move k disks from a to c using b
        if k == 0:
            return
        rec(k - 1, a, c, b)
        moves.append(f'{a} {c}')
        rec(k - 1, b, a, c)

    rec(n, 1, 2, 3)
    return f'{len(moves)}\n' + '\n'.join(moves) + '\n'


HANOI = dict(
    slug='tower-of-hanoi', cses=2165, title='Tower of Hanoi',
    statement='''
There are three stacks numbered 1, 2 and 3. Stack 1 holds `n` disks of different sizes, with the largest at the bottom and the smallest on top. Move all the disks to stack 3.

In one move you take the top disk of a stack and put it on top of another stack. A disk may never be placed on top of a smaller disk.

Find a solution that uses the minimum number of moves.

**Input**

A single integer `n`.

**Output**

First print `k`, the minimum number of moves. Then print `k` lines describing the moves in order; each line contains two integers `a` and `b`, meaning a disk is moved from stack `a` to stack `b`.

**Constraints:**

- 1 ≤ n ≤ 16
''',
    hints=['To move n disks from 1 to 3: move n − 1 disks from 1 to 2, move the largest disk to 3, then move the n − 1 disks from 2 to 3. That takes 2^n − 1 moves.'],
    samples=[('2\n', '3\n1 2\n1 3\n2 3\n')],
    gen=lambda rng: [f'{n}\n' for n in [1, 3, 5, 10, 15, 16]],
    solve=hanoi_solve,
)


# 15. Creating Strings -------------------------------------------------------

def cs_solve(inp):
    s = inp.split()[0]
    res = sorted(set(''.join(p) for p in permutations(s)))
    return f'{len(res)}\n' + '\n'.join(res) + '\n'


CREATING = dict(
    slug='creating-strings', cses=1622, title='Creating Strings',
    statement='''
Given a string, list every distinct string that can be formed by rearranging its characters.

**Input**

A single line with a string of `n` characters, each between `a` and `z`.

**Output**

First print `k`, the number of distinct strings. Then print the `k` strings in alphabetical order, one per line.

**Constraints:**

- 1 ≤ n ≤ 8
''',
    hints=['Sort the characters and repeatedly take the next permutation (std::next_permutation in C++), or backtrack using letter counts so duplicates never appear.'],
    samples=[('aabac\n', '20\naaabc\naaacb\naabac\naabca\naacab\naacba\nabaac\nabaca\nabcaa\nacaab\nacaba\nacbaa\nbaaac\nbaaca\nbacaa\nbcaaa\ncaaab\ncaaba\ncabaa\ncbaaa\n')],
    gen=lambda rng: ['a\n', 'zz\n', 'ba\n', 'abc\n', 'hgfedcba\n', 'aaaabbbb\n', 'zzzzzzzz\n', 'cojudge\n', 'abacabad\n'],
    solve=cs_solve,
)


# 16. Apple Division ---------------------------------------------------------

def apple_solve(inp):
    v = ints(inp)
    w = v[1:1 + v[0]]
    total = sum(w)
    sums = [0]
    for x in w[:-1]:  # fix the last apple in the second group (symmetry)
        sums += [s + x for s in sums]
    return f'{min(abs(total - 2 * s) for s in sums)}\n'


def apple_gen(rng):
    tests = ['1\n7\n', '2\n1000000000 1000000000\n', '2\n1 1000000000\n', '3\n1 2 3\n']
    for n in [10, 20, 20, 20]:
        tests.append(f'{n}\n' + ' '.join(str(rng.randint(1, 10**9)) for _ in range(n)) + '\n')
    tests.append('20\n' + ' '.join(str(2**i) for i in range(20)) + '\n')
    tests.append('20\n' + ' '.join(['1000000000'] * 20) + '\n')
    return tests


APPLES = dict(
    slug='apple-division', cses=1623, title='Apple Division',
    statement='''
There are `n` apples with known weights. Divide them into two groups so that the difference between the total weights of the groups is as small as possible.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `p[1], p[2], ..., p[n]`: the weights.

**Output**

The minimum possible difference between the two groups' weights.

**Constraints:**

- 1 ≤ n ≤ 20
- 1 ≤ p[i] ≤ 10^9
''',
    hints=['With n ≤ 20 you can try all 2^n ways to choose the first group, e.g. with a bitmask or recursion. Sums need 64-bit integers.'],
    difficulty='Easy',
    samples=[('5\n3 2 7 4 1\n', '1\n')],
    gen=apple_gen, solve=apple_solve,
)


PROBLEMS = [BITSTRINGS, TRAILING, COINS, PALINDROME, GRAY, HANOI, CREATING, APPLES]
