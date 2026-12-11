DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Start with the sorted array `[1, 2, ..., n]` and a permutation `p[1], ..., p[n]`. In each round every element moves at the same time: the element at position `i` moves to position `p[i]`.

After how many rounds is the array sorted again for the first time?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `p[1], ..., p[n]`.

**Output**

Print the number of rounds modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- `p` is a permutation of `1, ..., n`
'''

HINTS = ['Each cycle of the permutation returns to its original state after (cycle length) rounds, so the answer is the least common multiple of all cycle lengths.',
         'The LCM can be astronomically large: factorise every cycle length and keep the highest power of each prime, multiplying them modulo 10^9+7 at the end.']

SAMPLES = [('8\n5 3 2 6 4 1 8 7\n', '4\n')]


def perm_with_cycles(rng, lengths):
    n = sum(lengths)
    labels = list(range(1, n + 1))
    rng.shuffle(labels)
    p = [0] * (n + 1)
    i = 0
    for L in lengths:
        cyc = labels[i:i + L]
        for j in range(L):
            p[cyc[j]] = cyc[(j + 1) % L]
        i += L
    return f'{n}\n' + ' '.join(map(str, p[1:])) + '\n'


def gen(rng):
    tests = ['1\n1\n', '2\n2 1\n', perm_with_cycles(rng, [5]), perm_with_cycles(rng, [2, 3, 4, 6])]
    p = list(range(1, 1001))
    rng.shuffle(p)
    tests.append('1000\n' + ' '.join(map(str, p)) + '\n')
    # distinct primes: the LCM is a huge product, far beyond 64 bits
    primes = [q for q in range(2, 2000) if all(q % d for d in range(2, int(q ** 0.5) + 1))]
    lengths, total = [], 0
    for q in primes:
        if total + q > 30000:
            break
        lengths.append(q)
        total += q
    tests.append(perm_with_cycles(rng, lengths))
    tests.append(perm_with_cycles(rng, [4096, 3**8, 5**5, 7**3] + [1] * 10))  # prime powers
    p = list(range(1, 30001))
    rng.shuffle(p)
    tests.append('30000\n' + ' '.join(map(str, p)) + '\n')
    return tests
