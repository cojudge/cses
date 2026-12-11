import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    # Literal ids: 2*x = "topping x included", 2*x + 1 = "topping x not included" (x 0-based).
    nodes = 2 * m
    graph = [[] for _ in range(nodes)]
    reverse = [[] for _ in range(nodes)]
    for i in range(n):
        s1, x1, s2, x2 = data[2 + 4 * i:6 + 4 * i]
        p = 2 * (int(x1) - 1) + (s1 == b'-')
        q = 2 * (int(x2) - 1) + (s2 == b'-')
        # (p or q)  ==  (not p -> q) and (not q -> p)
        for a, b in ((p ^ 1, q), (q ^ 1, p)):
            graph[a].append(b)
            reverse[b].append(a)

    # Kosaraju pass 1: finishing order.
    seen = [False] * nodes
    order = []
    for root in range(nodes):
        if seen[root]:
            continue
        seen[root] = True
        stack = [(root, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(graph[v]):
                stack.append((v, i + 1))
                u = graph[v][i]
                if not seen[u]:
                    seen[u] = True
                    stack.append((u, 0))
            else:
                order.append(v)

    # Pass 2: components are discovered in topological order of the condensation.
    comp = [-1] * nodes
    count = 0
    for root in reversed(order):
        if comp[root] >= 0:
            continue
        comp[root] = count
        stack = [root]
        while stack:
            v = stack.pop()
            for u in reverse[v]:
                if comp[u] < 0:
                    comp[u] = count
                    stack.append(u)
        count += 1

    answer = []
    for x in range(m):
        yes, no = comp[2 * x], comp[2 * x + 1]
        if yes == no:
            sys.stdout.write('IMPOSSIBLE\n')
            return
        # Choose the literal whose component comes later in topological order.
        answer.append('+' if yes > no else '-')
    sys.stdout.write(' '.join(answer) + '\n')


main()
