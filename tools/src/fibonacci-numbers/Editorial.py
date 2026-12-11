import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])

    # Fast doubling, scanning the bits of n from most to least significant.
    # Invariant: (a, b) = (F[k], F[k+1]) for the prefix k built so far.
    a, b = 0, 1  # (F[0], F[1])
    for bit in bin(n)[2:]:
        # Double k -> 2k using
        #   F[2k]   = F[k] * (2*F[k+1] - F[k])
        #   F[2k+1] = F[k]^2 + F[k+1]^2
        c = a * ((2 * b - a) % MOD) % MOD
        d = (a * a + b * b) % MOD
        if bit == "0":
            a, b = c, d
        else:
            # Advance to 2k+1: (F[2k+1], F[2k+2]) and F[2k+2] = F[2k] + F[2k+1].
            a, b = d, (c + d) % MOD
    sys.stdout.write(str(a) + "\n")


main()
