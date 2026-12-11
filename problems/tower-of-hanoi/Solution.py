import sys

def main():
    n = int(input())
    moves = []

    def solve(k, a, b, c):
        if k == 0:
            return
        solve(k - 1, a, c, b)
        moves.append("%d %d" % (a, c))
        solve(k - 1, b, a, c)

    solve(n, 1, 2, 3)
    sys.stdout.write("%d\n%s\n" % (len(moves), '\n'.join(moves)))

main()
