import sys


def main():
    n = int(sys.stdin.buffer.read().split()[0])

    # sieve of Eratosthenes up to 2n + 1
    limit = 2 * n + 1
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))

    partner = [0] * (n + 1)
    top = n
    while top > 0:
        prime = top + 1
        while not is_prime[prime]:
            prime += 1                  # Bertrand: prime <= 2 * top
        for i in range(prime - top, top + 1):
            partner[i] = prime - i      # i + partner[i] == prime
        top = prime - top - 1           # numbers 1..top are still unpaired

    first = ' '.join(map(str, range(1, n + 1)))
    second = ' '.join(map(str, partner[1:]))
    sys.stdout.write(first + '\n' + second + '\n')


main()
