import sys

# Naive attempt: every misplaced element is swapped directly with its
# target position in a single round; a position may then be used twice
# in the same round (and 3-cycles are not sorted by one round anyway).
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
arr = [0] + data[1:1 + n]
swaps = []
for i in range(1, n + 1):
    if arr[i] != i:
        j = arr[i]
        swaps.append((i, j))
        arr[i], arr[j] = arr[j], arr[i]
out = ['1', str(len(swaps))] + [f'{a} {c}' for a, c in swaps]
sys.stdout.write('\n'.join(out) + '\n')
