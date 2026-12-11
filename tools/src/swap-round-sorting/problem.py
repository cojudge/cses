DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are given a permutation of `1, ..., n`. A *swap round* consists of choosing any number of pairwise disjoint pairs of positions and swapping the elements in each pair simultaneously. Find the minimum possible number of swap rounds needed to sort the permutation into increasing order, and exhibit a sequence of rounds attaining it.

**Input**

- The first line contains `n`.
- The second line contains `n` integers: the permutation.

**Output**

First print `k`, the minimum number of rounds. Then, for each round, print a line with the number of swaps in that round followed by `2 * swaps` integers: for each swap, the two indices to swap. Indices are 1-based and refer to positions in the current array. Any valid optimal sequence may be printed.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
'''

HINTS = ['Decompose the permutation into cycles: a cycle of length 2 needs one round, any longer cycle needs two.',
         'For a long cycle, round 1 swaps the first element with every other element of the cycle in turn (one buffer position), round 2 swaps it back with each of them in reverse order.']

SAMPLES = [('5\n5 2 1 3 4\n', '2\n2\n1 3\n4 5\n1\n3 5\n')]


def gen(rng):
    def fmt(perm):
        return f'{len(perm)}\n' + ' '.join(map(str, perm)) + '\n'

    def random_perm(n):
        values = list(range(1, n + 1))
        rng.shuffle(values)
        return values

    return [
        fmt([1]),
        fmt([2, 1]),
        fmt([1, 2, 3, 4, 5]),
        fmt([5, 4, 3, 2, 1]),
        fmt(list(range(2, 3001)) + [1]),
        fmt(random_perm(1000)),
        fmt(random_perm(15000)),
    ]
