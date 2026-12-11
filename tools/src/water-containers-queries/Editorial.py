import sys
from math import gcd


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        a, b, x = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        # Every reachable amount in container A is a multiple of
        # gcd(a, b), and by Bézout's identity the extended Euclidean
        # pouring routine realizes every multiple of gcd(a, b) that
        # fits in A.
        out.append('YES' if x <= a and x % gcd(a, b) == 0 else 'NO')
    sys.stdout.write("\n".join(out) + "\n")


main()
