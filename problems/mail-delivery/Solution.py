import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]  # (neighbour, street id)
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append((b, i))
        adj[b].append((a, i))

    if any(len(adj[v]) % 2 for v in range(1, n + 1)):
        sys.stdout.write('IMPOSSIBLE\n')
        return

    # Hierholzer: walk unused streets; when stuck, the crossing is final in the route.
    used = [False] * m
    pointer = [0] * (n + 1)
    stack = [1]
    route = []
    while stack:
        v = stack[-1]
        while pointer[v] < len(adj[v]) and used[adj[v][pointer[v]][1]]:
            pointer[v] += 1
        if pointer[v] == len(adj[v]):
            route.append(stack.pop())
        else:
            u, street = adj[v][pointer[v]]
            used[street] = True
            stack.append(u)

    if len(route) != m + 1:  # some streets are not connected to the post office
        sys.stdout.write('IMPOSSIBLE\n')
        return
    sys.stdout.write(' '.join(map(str, route)) + '\n')


main()
