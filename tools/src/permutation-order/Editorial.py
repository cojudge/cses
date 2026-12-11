import sys
from math import factorial


def kth_permutation(n, k):
    """k-th (1-based) permutation of 1..n in lexicographic order."""
    rank = k - 1
    remaining = list(range(1, n + 1))
    result = []
    for length in range(n, 0, -1):
        block = factorial(length - 1)   # permutations sharing the same first element
        index, rank = divmod(rank, block)
        result.append(remaining.pop(index))
    return result


def permutation_rank(perm):
    """1-based lexicographic position of perm among permutations of its values."""
    n = len(perm)
    remaining = sorted(perm)
    rank = 0
    for i, value in enumerate(perm):
        index = remaining.index(value)  # how many unused values are smaller
        rank += index * factorial(n - 1 - i)
        remaining.pop(index)
    return rank + 1


def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        kind, n = int(data[pos]), int(data[pos + 1])
        if kind == 1:
            out.append(' '.join(map(str, kth_permutation(n, int(data[pos + 2])))))
            pos += 3
        else:
            out.append(str(permutation_rank([int(v) for v in data[pos + 2:pos + 2 + n]])))
            pos += 2 + n
    sys.stdout.write('\n'.join(out) + '\n')


main()
