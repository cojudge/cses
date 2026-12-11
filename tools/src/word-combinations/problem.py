DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a string of length `n` and a dictionary of `k` distinct words. In how many ways can the string be written as a concatenation of dictionary words? Each word may be used any number of times.

**Input**

- The first line contains the string (lowercase letters `a`–`z`).
- The second line contains `k`.
- Each of the next `k` lines contains a word (lowercase letters).

**Output**

Print the number of ways modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 5000
- 1 ≤ k ≤ 10^5
- all words are distinct
- the total length of the words is at most 10^6
'''

HINTS = ['Let ways[i] be the number of ways to build the prefix of length i; then ways[j] += ways[i] for every dictionary word equal to s[i..j).',
         'Put the words into a trie and, from every position i, walk down the trie along s to find all words starting at i.']

SAMPLES = [('ababc\n4\nab\nabab\nc\ncb\n', '2\n')]


def fmt(s, words):
    return f'{s}\n{len(words)}\n' + '\n'.join(words) + '\n'


def gen(rng):
    tests = [fmt('a', ['a']), fmt('a', ['b']), fmt('ab', ['a', 'b', 'ab', 'ba'])]
    # Fibonacci-like explosion: needs the modulus
    tests.append(fmt('a' * 5000, ['a', 'aa', 'aaa']))
    s = ''.join(rng.choice('ab') for _ in range(300))
    words = {s[i:j] for i in range(0, 300, 7) for j in range(i + 1, min(300, i + 6))}
    tests.append(fmt(s, sorted(words)))
    s = ''.join(rng.choice('abc') for _ in range(5000))
    words = set()
    while len(words) < 100:   # only 120 distinct strings of length <= 4 over 'abc' exist
        i = rng.randrange(5000)
        words.add(s[i:i + rng.randint(1, 4)])
    tests.append(fmt(s, sorted(words)))
    # long words: many prefix matches per position, total length 10^6
    s = 'a' * 4999 + 'b'
    words = ['a' * L for L in range(1, 1000)] + ['a' * 999 + 'b'] + [''.join(rng.choice('ab') for _ in range(5)) for _ in range(0)]
    total = sum(map(len, words))
    extra = []
    while total < 10**6 - 1000:
        w = ''.join(rng.choice('xyz') for _ in range(rng.randint(1, 1000)))
        extra.append(w)
        total += len(w)
    tests.append(fmt(s, sorted(set(words + extra))))
    # many short distinct words
    words = set()
    while len(words) < 100000:
        words.add(''.join(rng.choice('ab') for _ in range(rng.randint(1, 17))))
    s = ''.join(rng.choice('ab') for _ in range(5000))
    tests.append(fmt(s, sorted(words)))
    return tests
