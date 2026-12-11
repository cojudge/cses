import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]

    limit = max(2, max(xs) if xs else 2)
    spf = list(range(limit + 1))
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    prime_index = {}
    for v in range(2, limit + 1):
        if spf[v] == v:
            prime_index[v] = len(prime_index)

    def parity_mask(x):
        # Bitmask over primes <= 5000 of primes with odd exponent in x.
        mask = 0
        while x > 1:
            p = spf[x]
            odd = 0
            while x % p == 0:
                x //= p
                odd ^= 1
            if odd:
                mask |= 1 << prime_index[p]
        return mask

    # A subset product is a square iff the xor of the parity masks is
    # zero. The subsets summing to zero form a linear subspace of
    # dimension n - rank over GF(2), so there are 2^(n - rank) of them
    # (the empty subset included). Gaussian elimination on the masks
    # with Python integers as bitsets finds the rank.
    basis = {}
    rank = 0
    for x in xs:
        v = parity_mask(x)
        while v:
            b = v.bit_length() - 1
            if b in basis:
                v ^= basis[b]
            else:
                basis[b] = v
                rank += 1
                break

    sys.stdout.write(str(pow(2, n - rank, MOD)) + "\n")


main()
