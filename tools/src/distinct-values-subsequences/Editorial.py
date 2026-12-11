import sys
from collections import Counter

MOD = 10**9 + 7


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    counts = Counter(data[1:1 + n])

    ways = 1
    for occurrences in counts.values():
        ways = ways * (occurrences + 1) % MOD
    print((ways - 1) % MOD)          # remove the empty subsequence


main()
