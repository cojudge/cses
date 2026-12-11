import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    missing = [0] * (n + 1)  # number of unfinished prerequisites
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        missing[b] += 1

    order = [v for v in range(1, n + 1) if missing[v] == 0]
    i = 0
    while i < len(order):  # `order` doubles as the queue
        v = order[i]
        i += 1
        for u in adj[v]:
            missing[u] -= 1
            if missing[u] == 0:
                order.append(u)

    if len(order) < n:
        sys.stdout.write('IMPOSSIBLE\n')  # the leftover courses lie on or behind a cycle
    else:
        sys.stdout.write(' '.join(map(str, order)) + '\n')


main()
