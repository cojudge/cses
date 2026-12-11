import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    seen = Counter({0: 1})          # prefix sums seen so far; the empty prefix has sum 0
    prefix = 0
    count = 0
    for i in range(n):
        prefix += int(data[2 + i])
        count += seen[prefix - target]   # a subarray ends here for every earlier prefix = prefix - target
        seen[prefix] += 1
    print(count)


main()
