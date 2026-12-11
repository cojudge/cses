import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    w = list(map(int, data[1:n + 1]))
    total = sum(w)
    sums = [0]
    for x in w[:-1]:  # the last apple can stay in the second group (symmetry)
        sums += [s + x for s in sums]
    print(min(abs(total - 2 * s) for s in sums))

main()
