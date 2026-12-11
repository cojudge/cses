import sys


def kth_removed(n, k):
    """k-th removed child when every second child of 1..n is removed."""
    if n == 1:
        return 1
    half = n // 2
    if k <= half:
        return 2 * k  # removed during the first pass: 2, 4, ..., 2*half
    rest = kth_removed((n + 1) // 2, k - half)
    if n % 2 == 0:
        # Survivors are 1, 3, 5, ..., n-1 and child 1 is skipped next, like a fresh game.
        return 2 * rest - 1
    # n is odd: the last removal was n-1, so n is skipped next and 1 is removed.
    # The new game is on n, 1, 3, ..., n-2 (in this order).
    return n if rest == 1 else 2 * rest - 3


def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    out = [kth_removed(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(q)]
    sys.stdout.write('\n'.join(map(str, out)) + '\n')


main()
