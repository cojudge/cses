import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, min_len, max_len = int(data[0]), int(data[1]), int(data[2])
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + int(data[3 + i])

    # candidates: start indices j with prefix[j] increasing; the front is the minimum in the window
    candidates = deque()
    best = None
    for end in range(min_len, n + 1):
        newest = end - min_len                  # start index that just became allowed
        while candidates and prefix[candidates[-1]] >= prefix[newest]:
            candidates.pop()
        candidates.append(newest)
        while candidates[0] < end - max_len:    # start would make the subarray too long
            candidates.popleft()
        value = prefix[end] - prefix[candidates[0]]
        if best is None or value > best:
            best = value
    print(best)


main()
