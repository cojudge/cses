import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    x = data[2:2 + n]  # values are only compared, so the raw tokens work as keys
    count = {}
    distinct = 0
    out = []
    for i in range(n):
        v = x[i]
        count[v] = count.get(v, 0) + 1
        if count[v] == 1:
            distinct += 1
        if i >= k:
            old = x[i - k]
            count[old] -= 1
            if count[old] == 0:
                distinct -= 1
        if i >= k - 1:
            out.append(distinct)
    sys.stdout.write(' '.join(map(str, out)) + '\n')


main()
