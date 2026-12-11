import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    b = [int(x) for x in data[1 + n:1 + 2 * n]]

    # Let d[i] = a[i] - b[i] be child i's surplus. If C is the net flow
    # across the edge from child n back to child 1, conservation at
    # each child forces the flow across the edge after child i to be
    # C plus the prefix sum of d up to i. The total number of steps is
    # the sum of absolute flows, minimised by choosing C as minus a
    # median of the prefix sums.
    prefs = []
    running = 0
    for i in range(n):
        running += a[i] - b[i]
        prefs.append(running)

    median = sorted(prefs)[n // 2]
    answer = sum(abs(p - median) for p in prefs)
    sys.stdout.write(str(answer) + "\n")


main()
