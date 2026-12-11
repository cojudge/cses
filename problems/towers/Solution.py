import sys
from bisect import bisect_right


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    tops = []                      # current top of every tower, sorted ascending
    for i in range(n):
        size = int(data[1 + i])
        # the tower with the smallest top that is strictly larger than the cube
        idx = bisect_right(tops, size)
        if idx == len(tops):
            tops.append(size)      # no tower can take it: start a new one
        else:
            tops[idx] = size
    print(len(tops))


main()
