import sys


def main():
    n, k = map(int, sys.stdin.buffer.read().split())
    low, high = 1, n
    result = []
    for _ in range(n):
        remaining = high - low + 1
        if k >= remaining - 1:
            # the largest unused number forms an inversion with every later number
            result.append(high)
            high -= 1
            k -= remaining - 1
        else:
            result.append(low)
            low += 1
    sys.stdout.write(' '.join(map(str, result)) + '\n')


main()
