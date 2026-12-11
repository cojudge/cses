import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    best = None
    ending_here = 0                       # best sum of a subarray ending at the current element
    for i in range(n):
        value = int(data[1 + i])
        ending_here = value if ending_here < 0 else ending_here + value
        if best is None or ending_here > best:
            best = ending_here
    print(best)


main()
