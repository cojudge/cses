DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A radio station has a playlist of `n` songs, where song `i` has id `k[i]`. Find the length of the longest contiguous block of the playlist in which all songs have different ids.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `k[1], ..., k[n]`.

**Output**

One integer: the length of the longest block of distinct songs.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k[i] ≤ 10^9
'''

HINTS = ['Use a sliding window; when the new song already occurs inside the window, move the left end just past its previous occurrence.']

SAMPLES = [('8\n1 2 1 3 2 7 4 2\n', '5\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    return [
        '1\n5\n', '4\n7 7 7 7\n', '5\n1 2 3 4 5\n',
        f'10\n{line(ints(rng, 10, 1, 5))}\n', f'100\n{line(ints(rng, 100, 1, 30))}\n',
        f'10000\n{line(ints(rng, 10000, 1, 40000))}\n',
        f'20000\n{line(ints(rng, 20000, 1, 10**6))}\n',
        f'{n}\n{line([i % 1000 + 1 for i in range(n)])}\n',
    ]
