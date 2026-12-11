import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]

    # The answer sums d(a, b) over all subarrays. Swap the summation
    # by value: each distinct value v contributes the number of
    # subarrays containing v at least once. Those are all subarrays
    # minus the subarrays avoiding v, which lie inside the gaps
    # between consecutive occurrences of v (plus the two end gaps).
    last_pos = {}
    avoiding = 0
    for i, x in enumerate(xs):
        if x in last_pos:
            gap = i - last_pos[x] - 1
        else:
            gap = i  # elements before the first occurrence
        avoiding += gap * (gap + 1) // 2
        last_pos[x] = i
    for pos in last_pos.values():
        gap = n - 1 - pos
        avoiding += gap * (gap + 1) // 2

    total_subarrays = n * (n + 1) // 2
    answer = len(last_pos) * total_subarrays - avoiding
    sys.stdout.write(str(answer) + "\n")


main()
