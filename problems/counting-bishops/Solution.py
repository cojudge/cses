import sys

MOD = 1_000_000_007


def colour_poly(widths, k):
    # Rook placements on rows whose column sets are nested intervals.
    # Processing rows in increasing width, a row of width a can take
    # its bishop in a - (t-1) cells when t-1 bishops are already
    # placed (their columns all lie inside this row's interval).
    widths = sorted(widths)
    dp = [0] * (min(k, len(widths)) + 1)
    dp[0] = 1
    placed_limit = 0
    for a in widths:
        upper = min(placed_limit + 1, k)
        for t in range(upper, 0, -1):
            ways = a - (t - 1)
            if ways > 0:
                dp[t] = (dp[t] + dp[t - 1] * ways) % MOD
        placed_limit = upper
    return dp


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n, k = int(data[0]), int(data[1])

    def diag_len(s):
        return min(s, 2 * n - 2 - s) + 1

    # Bishops on black squares never attack bishops on white squares.
    # Within one colour, rotating the board by 45 degrees turns the
    # anti-diagonals into rows with nested column intervals whose
    # lengths are the anti-diagonal lengths of that colour.
    black = colour_poly([diag_len(s) for s in range(0, 2 * n - 1, 2)], k)
    white = colour_poly([diag_len(s) for s in range(1, 2 * n - 1, 2)], k)

    answer = 0
    for i, ways_black in enumerate(black):
        j = k - i
        if 0 <= j < len(white):
            answer = (answer + ways_black * white[j]) % MOD

    sys.stdout.write(str(answer) + "\n")


main()
