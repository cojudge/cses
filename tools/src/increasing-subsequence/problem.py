DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, find the length of its longest increasing subsequence: the longest sequence that can be obtained by deleting some elements (keeping the order of the rest) and in which every element is larger than the previous one.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the length of the longest increasing subsequence.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Maintain tails[l] = the smallest possible last element of an increasing subsequence of length l+1. Each x replaces the first tail that is at least x.']

SAMPLES = [('8\n7 3 5 3 6 2 9 8\n', '4\n')]


def gen(rng):
    tests = [
        '1\n7\n',
        '5\n1 2 3 4 5\n',
        '5\n5 4 3 2 1\n',
        '6\n4 4 4 4 4 4\n',
        '8\n7 3 5 3 6 2 9 8\n',
        '10\n1 3 5 3 6 2 9 8 10 4\n',
    ]
    m = 200000
    tests.append(f'{m}\n' + ' '.join(str(i + 1) for i in range(m)) + '\n')
    tests.append(f'{m}\n' + ' '.join(str(m - i) for i in range(m)) + '\n')
    vals = [rng.randint(1, 1000) for _ in range(m)]
    tests.append(f'{m}\n' + ' '.join(map(str, vals)) + '\n')
    # One maximum-size test.
    vals = [rng.randint(1, 1000) for _ in range(200000)]
    tests.append('200000\n' + ' '.join(map(str, vals)) + '\n')
    return tests


def solve(inp):
    from bisect import bisect_left

    data = list(map(int, inp.split()))
    n = data[0]
    tails = []
    for x in data[1:1 + n]:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return f'{len(tails)}\n'
