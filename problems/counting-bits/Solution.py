import sys


def main():
    n = int(sys.stdin.buffer.read().split()[0])
    count = n + 1  # we look at the numbers 0..n (0 adds no ones)
    total = 0
    for bit in range(n.bit_length()):
        half = 1 << bit          # length of a run of zeros (and of ones)
        period = half << 1
        full_periods, rest = divmod(count, period)
        total += full_periods * half + max(0, rest - half)
    sys.stdout.write(f'{total}\n')


main()
