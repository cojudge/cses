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
        for _ in range(n):
            xor_sum ^= int(next(values))
        # Normal Nim: the xor of all heap sizes decides the winner.
        out.append("first" if xor_sum != 0 else "second")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
