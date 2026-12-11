import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, wanted = int(data[0]), int(data[1])
    times = list(map(int, data[2:2 + n]))

    low, high = 1, min(times) * wanted       # the fastest machine alone needs this long
    while low < high:
        mid = (low + high) // 2
        produced = sum(mid // k for k in times)
        if produced >= wanted:
            high = mid
        else:
            low = mid + 1
    print(low)


main()
