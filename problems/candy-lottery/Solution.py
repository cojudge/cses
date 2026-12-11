import sys


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n, k = int(data[0]), int(data[1])

    # P(max = m) = P(all children get at most m) - P(all get at most m-1)
    #            = (m/k)^n - ((m-1)/k)^n.
    expected = 0.0
    for m in range(1, k + 1):
        prob_max_equals_m = (m / k) ** n - ((m - 1) / k) ** n
        expected += m * prob_max_equals_m

    sys.stdout.write(f"{expected:.6f}\n")


main()
