import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    a = [int(v) for v in data[2:2 + n]]

    # pair_with_sum[s] = some pair (i, j), i < j < k, with a[i] + a[j] = s,
    # where k is the smallest index of the pair currently being examined.
    pair_with_sum = {}
    for k in range(1, n):
        for l in range(k + 1, n):
            partner = pair_with_sum.get(target - a[k] - a[l])
            if partner is not None:
                i, j = partner
                sys.stdout.write(f"{i + 1} {j + 1} {k + 1} {l + 1}\n")
                return
        # only now may pairs ending at k be used, so indices never overlap
        for i in range(k):
            pair_with_sum.setdefault(a[i] + a[k], (i, k))
    sys.stdout.write("IMPOSSIBLE\n")


main()
