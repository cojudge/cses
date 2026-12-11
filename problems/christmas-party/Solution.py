import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    if n == 0:
        sys.stdout.write("1\n")
        return
    # D[k] = number of derangements of k gifts. D[0] = 1, D[1] = 0, and
    # D[k] = (k-1) * (D[k-1] + D[k-2]): gift k goes to one of k-1 children,
    # and the remaining gifts either also avoid their owner, or the two
    # children swap gifts. Only the last two values are needed.
    prev2, prev1 = 1, 0  # D[0], D[1]
    if n == 1:
        sys.stdout.write("0\n")
        return
    for k in range(2, n + 1):
        cur = (k - 1) * (prev1 + prev2) % MOD
        prev2, prev1 = prev1, cur
    sys.stdout.write(str(prev1) + "\n")


main()
