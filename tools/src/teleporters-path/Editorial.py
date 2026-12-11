import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        indegree[b] += 1

    # Degree conditions for an Euler path that starts at 1 and ends at n.
    for v in range(1, n + 1):
        balance = len(adj[v]) - indegree[v]
        expected = 1 if v == 1 else (-1 if v == n else 0)
        if balance != expected:
            sys.stdout.write('IMPOSSIBLE\n')
            return

    # Hierholzer: each adjacency list is consumed from the back, so every teleporter is used once.
    stack = [1]
    route = []
    while stack:
        v = stack[-1]
        if adj[v]:
            stack.append(adj[v].pop())
        else:
            route.append(stack.pop())

    if len(route) != m + 1:  # some teleporters are not reachable from level 1
        sys.stdout.write('IMPOSSIBLE\n')
        return
    route.reverse()
    sys.stdout.write(' '.join(map(str, route)) + '\n')


main()
