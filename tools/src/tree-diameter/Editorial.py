import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    adj = [[] for _ in range(n + 1)]
    for i in range(1, 1 + 2 * (n - 1), 2):
        a, b = data[i], data[i + 1]
        adj[a].append(b)
        adj[b].append(a)

    # Root the tree at node 1, iteratively (a long chain must not recurse).
    parent = [0] * (n + 1)
    parent[1] = -1
    order = []
    stack = [1]
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                stack.append(v)

    # Bottom-up: height[u] is the longest downward path from u. Any diameter
    # path has a highest node where its two branches meet, and there it is
    # the sum of the two longest child branches.
    height = [0] * (n + 1)
    diameter = 0
    for u in reversed(order):
        top1 = top2 = 0
        for v in adj[u]:
            if v == parent[u]:
                continue
            cand = height[v] + 1
            if cand > top1:
                top2 = top1
                top1 = cand
            elif cand > top2:
                top2 = cand
        height[u] = top1
        diameter = max(diameter, top1 + top2)

    sys.stdout.write(str(diameter) + '\n')


main()
