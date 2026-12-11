import sys


def pairwise_distance_sum(values):
    """Sum of |a - b| over all pairs, using sorted order and a running prefix sum."""
    values.sort()
    total = 0
    prefix = 0  # sum of the values before index i
    for i, v in enumerate(values):
        total += v * i - prefix
        prefix += v
    return total


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    xs = data[1:2 * n + 1:2]
    ys = data[2:2 * n + 1:2]
    # Python integers are unbounded, so the ~8e19 result needs no special care.
    sys.stdout.write(f'{pairwise_distance_sum(xs) + pairwise_distance_sum(ys)}\n')


main()
