import sys

MOD = 10**9 + 7


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    p = [0] + [int(v) for v in data[1:n + 1]]

    # Smallest prime factor of every number up to n, for fast factorisation.
    spf = list(range(n + 1))
    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i

    # The array is sorted again exactly when every cycle has completed a whole number of turns.
    highest = {}  # prime -> highest exponent among the cycle lengths
    seen = [False] * (n + 1)
    for start in range(1, n + 1):
        if seen[start]:
            continue
        length = 0
        v = start
        while not seen[v]:
            seen[v] = True
            v = p[v]
            length += 1
        while length > 1:
            prime, exponent = spf[length], 0
            while length % prime == 0:
                length //= prime
                exponent += 1
            if exponent > highest.get(prime, 0):
                highest[prime] = exponent

    answer = 1
    for prime, exponent in highest.items():
        answer = answer * pow(prime, exponent, MOD) % MOD
    sys.stdout.write(f'{answer}\n')


main()
