import sys


def build(n, k):
    if k * k < n:
        return 'IMPOSSIBLE'  # Erdős–Szekeres: a longer monotone subsequence must exist
    result = []
    high = n
    while high >= 1:
        low = max(1, high - k + 1)
        result.extend(range(low, high + 1))  # increasing block, blocks go from large to small
        high = low - 1
    return ' '.join(map(str, result))


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    lines = [build(data[1 + 2 * i], data[2 + 2 * i]) for i in range(t)]
    sys.stdout.write('\n'.join(lines) + '\n')


main()
