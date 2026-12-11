import sys

# Plausible wrong solution: it prints the sum of Manhattan distances
# of the tiles from their target squares, which is only a lower bound
# on the number of swaps and ignores interactions between tiles.
data = sys.stdin.buffer.read().split()
if data:
    vals = [int(x) for x in data[:9]]
    total = 0
    for idx, v in enumerate(vals):
        r, c = divmod(idx, 3)
        tr, tc = divmod(v - 1, 3)
        total += abs(r - tr) + abs(c - tc)
    sys.stdout.write(str(total) + "\n")
