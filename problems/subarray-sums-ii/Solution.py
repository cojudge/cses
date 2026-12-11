import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    seen = Counter({0: 1})           # occurrences of each prefix sum so far (empty prefix included)
    prefix = 0
    count = 0
    for i in range(n):
        prefix += int(data[2 + i])
        count += seen[prefix - target]
        seen[prefix] += 1
    print(count)


main()
