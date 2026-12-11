import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    remainders = Counter({0: 1})      # remainders of prefix sums, empty prefix included
    prefix = 0
    for i in range(n):
        prefix = (prefix + int(data[1 + i])) % n      # Python's % is already non-negative
        remainders[prefix] += 1
    # every pair of prefixes with equal remainder delimits one valid subarray
    print(sum(c * (c - 1) // 2 for c in remainders.values()))


main()
