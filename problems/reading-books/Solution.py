import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    times = list(map(int, data[1:1 + n]))
    total = sum(times)
    longest = max(times)
    # Normally both finish at `total`; a dominant book forces the other reader to wait for it.
    print(max(total, 2 * longest))


main()
