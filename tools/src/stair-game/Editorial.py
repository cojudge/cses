import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    values = iter(data)
    t = int(next(values))
    out = []
    for _ in range(t):
        n = int(next(values))
        xor_sum = 0
        for i in range(n):
            pile = int(next(values))
            # Stair number i+1. Balls only ever move one stair down, so
            # piles on odd stairs are determined by moves from even
            # stairs: the relevant Nim heaps are the even-numbered stairs.
            if i % 2 == 1:
                xor_sum ^= pile
        out.append("first" if xor_sum != 0 else "second")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
