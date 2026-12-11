import sys

# Plausible wrong solution: factor each number and multiply the exponents
# e_i instead of (e_i + 1). Primes therefore get answer 1 instead of 2.
LIMIT = 1000
is_composite = bytearray(LIMIT + 1)
primes = []
for i in range(2, LIMIT + 1):
    if not is_composite[i]:
        primes.append(i)
        for j in range(i * i, LIMIT + 1, i):
            is_composite[j] = 1

cache = {1: 1}


def wrong_tau(x):
    if x in cache:
        return cache[x]
    tmp = x
    result = 1
    for p in primes:
        if p * p > tmp:
            break
        if tmp % p == 0:
            e = 0
            while tmp % p == 0:
                tmp //= p
                e += 1
            result *= e  # bug: should be e + 1
    cache[x] = result
    return result


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    out = [str(wrong_tau(int(data[i + 1]))) for i in range(n)]
    sys.stdout.write("\n".join(out) + "\n")


main()
