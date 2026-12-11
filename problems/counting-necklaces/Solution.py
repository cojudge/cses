import sys

MOD = 10**9 + 7


def main():
    n, m = map(int, sys.stdin.buffer.read().split())
    # Burnside: rotation by i fixes m^gcd(i, n) colourings. Exactly phi(d) rotations
    # have gcd(i, n) = n / d, so sum over divisors d of n: phi(d) * m^(n / d).
    phi = list(range(n + 1))
    for p in range(2, n + 1):
        if phi[p] == p:  # p is prime
            for multiple in range(p, n + 1, p):
                phi[multiple] -= phi[multiple] // p
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += phi[d] * pow(m, n // d, MOD)
            if d != n // d:
                total += phi[n // d] * pow(m, d, MOD)
        d += 1
    answer = total % MOD * pow(n, MOD - 2, MOD) % MOD  # divide by n via Fermat inverse
    sys.stdout.write(f'{answer}\n')


main()
