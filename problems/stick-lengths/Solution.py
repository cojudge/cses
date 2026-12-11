import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    lengths = sorted(map(int, data[1:1 + n]))
    median = lengths[n // 2]
    print(sum(abs(length - median) for length in lengths))


main()
