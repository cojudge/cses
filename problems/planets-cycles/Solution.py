import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    nxt = [0] + [int(x) for x in data[1:n + 1]]

    answer = [0] * (n + 1)      # 0 = not computed yet
    position = [-1] * (n + 1)   # index on the walk currently being built
    for start in range(1, n + 1):
        if answer[start]:
            continue
        walk = []
        v = start
        while answer[v] == 0 and position[v] == -1:
            position[v] = len(walk)
            walk.append(v)
            v = nxt[v]
        if answer[v] == 0:
            # We came back to a planet of this very walk: walk[position[v]:] is a new cycle.
            cycle_start = position[v]
            cycle_length = len(walk) - cycle_start
            for u in walk[cycle_start:]:
                answer[u] = cycle_length
            walk = walk[:cycle_start]
        # The remaining planets form a tail; each one makes one more teleport than its successor.
        for u in reversed(walk):
            answer[u] = answer[nxt[u]] + 1
    sys.stdout.write(' '.join(map(str, answer[1:])) + '\n')


main()
