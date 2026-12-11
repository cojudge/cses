import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]

    # pref[i] = sum of the first i values (pref[0] = 0).
    pref = [0]
    for value in data[2:2 + n]:
        pref.append(pref[-1] + value)

    out = []
    idx = 2 + n
    for _ in range(q):
        a, b = data[idx], data[idx + 1]
        idx += 2
        out.append(str(pref[b] - pref[a - 1]))
    sys.stdout.write('\n'.join(out) + '\n')


main()
