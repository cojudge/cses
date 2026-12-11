import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    edges = []
    for i in range(n - 1):
        a, b, x = int(data[1 + 3 * i]), int(data[2 + 3 * i]), int(data[3 + 3 * i])
        edges.append((x, a, b))
    edges.sort(reverse=True)  # fastest connections first

    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    total = 0
    for x, a, b in edges:
        ra, rb = find(a), find(b)
        # Every pair (u in ra's component, w in rb's component) is connected for the first time
        # by this edge, and all other edges on its route are faster, so d(u, w) = x.
        total += x * size[ra] * size[rb]
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]
    sys.stdout.write(f'{total}\n')


main()
