import sys

MOD = 10**9 + 7


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        indegree[b] += 1

    # Kahn's algorithm gives a topological order; push counts forward along it.
    ways = [0] * (n + 1)
    ways[1] = 1
    queue = [v for v in range(1, n + 1) if indegree[v] == 0]
    for v in queue:  # the list grows while we iterate over it
        for u in adj[v]:
            ways[u] = (ways[u] + ways[v]) % MOD
            indegree[u] -= 1
            if indegree[u] == 0:
                queue.append(u)
    sys.stdout.write(f'{ways[n]}\n')


main()
