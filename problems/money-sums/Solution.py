import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    coins = [int(v) for v in data[1:n + 1]]

    reachable = 1  # bit s is set when sum s can be formed; bit 0 = empty subset
    for coin in coins:
        reachable |= reachable << coin

    total = sum(coins)
    sums = [s for s in range(1, total + 1) if (reachable >> s) & 1]
    sys.stdout.write(f"{len(sums)}\n{' '.join(map(str, sums))}\n")


main()
