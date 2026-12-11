import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        adj[int(data[2 + 2 * i])].append(int(data[3 + 2 * i]))

    # Topological order with an iterative DFS (reverse postorder).
    state = [0] * (n + 1)
    postorder = []
    for root in range(1, n + 1):
        if state[root]:
            continue
        state[root] = 1
        stack = [(root, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(adj[v]):
                stack.append((v, i + 1))
                u = adj[v][i]
                if not state[u]:
                    state[u] = 1
                    stack.append((u, 0))
            else:
                postorder.append(v)
    order = postorder[::-1]

    # cities[v] = most cities on a route 1 -> v (0 if v is unreachable from 1).
    cities = [0] * (n + 1)
    prev = [0] * (n + 1)
    cities[1] = 1
    for v in order:
        if cities[v] == 0:
            continue
        for u in adj[v]:
            if cities[v] + 1 > cities[u]:
                cities[u] = cities[v] + 1
                prev[u] = v

    if cities[n] == 0:
        sys.stdout.write('IMPOSSIBLE\n')
        return
    route = [n]
    while route[-1] != 1:
        route.append(prev[route[-1]])
    route.reverse()
    sys.stdout.write(f'{len(route)}\n{" ".join(map(str, route))}\n')


main()
