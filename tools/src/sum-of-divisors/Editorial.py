import sys

MOD = 1_000_000_007


def sum_of_divisors_upto(n):
    total = 0
    left = 1
    while left <= n:
        quotient = n // left          # floor(n / d) is constant on [left, right]
        right = n // quotient
        # d runs over [left, right], each contributing d * quotient.
        block = (left + right) * (right - left + 1) // 2
        total = (total + (block % MOD) * (quotient % MOD)) % MOD
        left = right + 1
    return total


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    sys.stdout.write(str(sum_of_divisors_upto(n)) + "\n")


main()
