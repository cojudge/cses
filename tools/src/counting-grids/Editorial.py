import sys

MOD = 10**9 + 7


def main():
    n = int(sys.stdin.buffer.read())
    cells = n * n
    # Cells form cycles under each rotation; a grid is fixed iff every cycle is one colour.
    identity = pow(2, cells, MOD)                 # every cell is its own cycle
    half_turn = pow(2, (cells + 1) // 2, MOD)     # cycles of length 2 (+ the centre if n is odd)
    quarter_turn = pow(2, (cells + 3) // 4, MOD)  # cycles of length 4 (+ the centre if n is odd)
    total = identity + half_turn + 2 * quarter_turn  # 90° and 270° fix the same number
    answer = total * pow(4, MOD - 2, MOD) % MOD    # Burnside: average over the 4 rotations
    sys.stdout.write(f'{answer}\n')


main()
