import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    # Residual graph as an edge list: edge e and its reverse e ^ 1.
    head = [[] for _ in range(n + 1)]
    to, cap = [], []
    for i in range(m):
        a, b, c = int(data[2 + 3 * i]), int(data[3 + 3 * i]), int(data[4 + 3 * i])
        head[a].append(len(to)); to.append(b); cap.append(c)
        head[b].append(len(to)); to.append(a); cap.append(0)

    source, sink = 1, n
    flow = 0
    # Edmonds-Karp: augment along a shortest path in the residual graph.
    while source != sink:
        via = [-1] * (n + 1)  # residual edge used to reach each computer
        via[source] = -2
        queue = deque([source])
        while queue and via[sink] == -1:
            v = queue.popleft()
            for e in head[v]:
                if cap[e] > 0 and via[to[e]] == -1:
                    via[to[e]] = e
                    queue.append(to[e])
        if via[sink] == -1:
            break
        # bottleneck along the path, then push it
        push = float('inf')
        v = sink
        while v != source:
            e = via[v]
            push = min(push, cap[e])
            v = to[e ^ 1]
        v = sink
        while v != source:
            e = via[v]
            cap[e] -= push
            cap[e ^ 1] += push
            v = to[e ^ 1]
        flow += push
    sys.stdout.write(f'{flow}\n')


main()
