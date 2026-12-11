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
        any_odd = False
        for _ in range(n):
            if int(next(values)) % 2 == 1:
                any_odd = True
        # Positions where every heap is even are exactly the losing
        # ones (see editorial.md), so an odd heap decides the game.
        out.append("first" if any_odd else "second")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
