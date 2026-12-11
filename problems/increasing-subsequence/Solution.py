import sys
from bisect import bisect_left


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    # tails[l] = the smallest possible last element of an increasing
    # subsequence of length l + 1 using the elements seen so far.
    # tails stays sorted, so each x replaces the first tail >= x
    # (bisect_left enforces strict increase) or extends the best length.
    tails = []
    for token in data[1:1 + n]:
        x = int(token)
        pos = bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x

    sys.stdout.write(str(len(tails)) + "\n")


main()
