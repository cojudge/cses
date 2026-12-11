import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a, b = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        adj[a].append(b)
        adj[b].append(a)

    team = [0] * (n + 1)  # 0 = not assigned yet
    for start in range(1, n + 1):
        if team[start]:
            continue
        team[start] = 1
        stack = [start]
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if team[u] == 0:
                    team[u] = 3 - team[v]  # the other team
                    stack.append(u)
                elif team[u] == team[v]:
                    sys.stdout.write('IMPOSSIBLE\n')
                    return
    sys.stdout.write(' '.join(map(str, team[1:])) + '\n')


main()
