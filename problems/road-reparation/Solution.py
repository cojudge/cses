import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    roads = []
    for i in range(m):
        a, b, c = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
        roads.append((c, a, b))
    roads.sort()

    parent = list(range(n + 1))

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:  # path compression
            parent[x], x = root, parent[x]
        return root

    # Kruskal: take the cheapest road that joins two different components.
    total = 0
    components = n
    for c, a, b in roads:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
            total += c
            components -= 1
    sys.stdout.write(f'{total}\n' if components == 1 else 'IMPOSSIBLE\n')


main()
