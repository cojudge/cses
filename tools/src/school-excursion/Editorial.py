import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    n, m = int(data[0]), int(data[1])
    edges = []
    idx = 2
    for _ in range(m):
        edges.append((int(data[idx]), int(data[idx + 1])))
        idx += 2

    # Connected components of the wish graph (union-find): every
    # component must choose one attraction together.
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

    comp_sizes = Counter(find(i) for i in range(1, n + 1)).values()

    # Subset sums of the component sizes as a bitset in a Python int:
    # bit s is set iff some subfamily of components has total size s.
    bits = 1
    for s in comp_sizes:
        bits |= bits << s

    answer = ''.join('1' if (bits >> i) & 1 else '0' for i in range(1, n + 1))
    sys.stdout.write(answer + "\n")


main()
