import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    xs = data[1::2][:n]
    ys = data[2::2][:n]

    # Shoelace formula: sum over edges of x[i] * y[i+1] - x[i+1] * y[i].
    # Its absolute value is exactly twice the (signed) area's magnitude,
    # with no division or floating point needed. Python integers are
    # exact; the sum can reach about 10^21 at the given limits.
    doubled = 0
    for i in range(n):
        j = (i + 1) % n
        doubled += xs[i] * ys[j] - xs[j] * ys[i]

    sys.stdout.write(str(abs(doubled)) + '\n')


main()
