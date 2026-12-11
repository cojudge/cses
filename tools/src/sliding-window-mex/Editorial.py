import sys
import heapq


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    # A window has k elements, so its mex is at most k: values above k never matter.
    x = [min(int(v), k + 1) for v in data[2:2 + n]]
    count = [0] * (k + 2)
    missing = list(range(k + 1))  # heap of candidate missing values (may contain stale entries)
    out = []
    for i in range(n):
        count[x[i]] += 1
        if i >= k:
            old = x[i - k]
            count[old] -= 1
            if count[old] == 0 and old <= k:
                heapq.heappush(missing, old)
        if i >= k - 1:
            # Lazy deletion: discard heap entries that are present in the window again.
            while count[missing[0]]:
                heapq.heappop(missing)
            out.append(missing[0])
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
